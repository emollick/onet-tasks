# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PMR\_Steptoe\_Ridge\_LC-420.docx

[Open the file](output/PMR_Steptoe_Ridge_LC-420.docx) · Word document, 184 KB

#### Product Modification Request

##### 1. Customer and application

| **Customer / site**          | Steptoe Ridge Pulse & Seed, bagging room, Oakesdale, WA                                                                             | **Rep**         | Charles Rios              |
|------------------------------|-------------------------------------------------------------------------------------------------------------------------------------|-----------------|---------------------------|
| **Customer contacts**        | Regina Martin, Operations Manager. Opal Jackson, bagging lead. Evelyn Lynch, operator. Dylan Harper, controls.                      | **Date**        | August 17, 2026           |
| **Product and unit trialed** | LC-420 standard unit, no options, S/N 420-1187, firmware 3.2. On Bagger 2, June 22 to July 17, 2026 (12 runs).                      | **PMR no.**     | (Engineering assigns)     |
| **Quantity and need date**   | 2 units, one each for Baggers 1 and 2. On site for the line-down week of November 9, 2026. Possibly a third in 2027, not committed. | **Review date** | Thursday, August 20, 2026 |

Steptoe Ridge net-weighs lentils, peas and chickpeas into 25 lb, 50 lb and 25 kg export bags. Each bagger has a fast gate, a dribble gate and a dump gate, and draws from a surge bin that a bucket leg refills. They need 8 bags a minute on 25 lb, 6 on 50 lb and 5.7 on 25 kg, not counting bag-hanging time. The room is unheated and classified Class II, Division 2, Group G throughout, and operators wear leather-palm gloves.

##### 2. Trial results against what the customer needs

| **Pack**     | **Bags counted** | **Measure**                           | **Customer limit** | **Trial result**              | **Gap**            |
|--------------|------------------|---------------------------------------|--------------------|-------------------------------|--------------------|
| 25 lb        | 306              | Bags outside 24.94 to 25.15 lb        | 1 in 100           | 35 bags, 11.4%                | 11 times the limit |
| 25 lb        | 306              | Average over label                    | 0.06 lb            | 0.097 lb                      | 0.04 lb too heavy  |
| 25 lb        | 306              | Cycle: fast + dribble + settle + dump | 7.5 s              | 8.4 s average (7.6 to 9.1)    | 0.9 s slow         |
| 50 lb        | 550              | Bags outside 49.90 to 50.25 lb        | 1 in 100           | 114 bags, 20.7%               | 21 times the limit |
| 50 lb        | 550              | Average over label                    | 0.10 lb            | 0.172 lb                      | 0.07 lb too heavy  |
| 50 lb        | 550              | Cycle                                 | 10.0 s             | 11.3 s average (10.5 to 12.2) | 1.3 s slow         |
| 25 kg export | 188              | Bags outside 55.02 to 55.37 lb        | 1 in 100           | 38 bags, 20.2%                | 20 times the limit |
| 25 kg export | 188              | Average over label                    | 0.10 lb            | 0.166 lb                      | 0.07 lb too heavy  |
| 25 kg export | 188              | Cycle                                 | 10.5 s             | 11.7 s average (11.0 to 12.5) | 1.2 s slow         |

Weights are checkweigher readings, which is how Steptoe Ridge judges a run. **Left out, of 1,149 log lines:** 24 test weights, 13 stopped bags (11 wrong recipe, 2 burst), 6 bags that passed a jammed checkweigher on 7/9, and 62 bags of the 7/8 run made after the crew changed the preact. With those 62 back in, 25 kg is 18.8% outside instead of 20.2%.

**How the weight changes with surge bin level** (same 1,044 bags, preact not changed). All 187 bags outside the limits were heavy, and 182 of them were filled with the bin above 60%.

(picture: Three scatter charts, one per pack size: over-label weight of each bag against surge bin level. Weight climbs with bin level and leaves the allowed band above about 60 percent.)

| **Pack**         | **Bin 40% or less**        | **Bin 41 to 60%**         | **Bin 61 to 80%**         | **Bin above 80%**        |
|------------------|----------------------------|---------------------------|---------------------------|--------------------------|
| **25 lb**        | +0.04 lb, 0 of 67 outside  | +0.08 lb, 1 of 70 (1.4%)  | +0.12 lb, 19 of 114 (17%) | +0.14 lb, 15 of 55 (27%) |
| **50 lb**        | +0.06 lb, 0 of 132 outside | +0.15 lb, 3 of 160 (1.9%) | +0.22 lb, 54 of 177 (31%) | +0.28 lb, 57 of 81 (70%) |
| **25 kg export** | +0.06 lb, 0 of 47 outside  | +0.14 lb, 1 of 60 (1.7%)  | +0.24 lb, 22 of 60 (37%)  | +0.29 lb, 15 of 21 (71%) |

**What the numbers say about the controller:**

- **The scale reads correctly. The gate shutoff point is what moves.** Test weights read 50.00 to 50.02 lb all 24 times, and the LC-420 matched the checkweigher within 0.05 lb on every bag both weighed.

- **A fuller bin makes a heavier bag.** From 20% to 90% bin, average weight climbs about 0.13 lb on 25 lb bags, 0.28 lb on 50 lb and 0.31 lb on 25 kg. All three products trialed did the same.

- **No single preact will fix it.** Working back through the log, the best fixed preact for each pack would still leave 1.6% of 25 lb, 4.9% of 50 lb and 4.3% of 25 kg bags outside. On 7/8 at 1.10 lb preact, 4 of 28 bags went light at low bin and 1 still went heavy at high bin.

- **The slow cycle is mostly setup.** The settle delay was left at the 2.0 s factory default. None of the bags made the cycle limit. See request 6.

##### 3. Requests

[TABLE]

† Test figure proposed by Latah Creek, not from the customer’s files. Regina or Dylan to confirm.

**Type:** OPT = catalog option or accessory. SET = setup change or training. FW = firmware. HW = hardware or enclosure. APP = agency approval or weights and measures. Use two if it needs two.

**Not requests:** the two burst bags and the 7/9 checkweigher jam. The crew’s notes put those down to causes other than the controller.

##### 4. Site limits the design has to live with

| **Space**               | Controller post plate is 12 W x 10 H. **Largest enclosure is 12 W x 10 H x 6 D in.** The bag clamp swings past the plate edge. The LC-420 is 10.5 x 8 x 4.5 in., so there are 1.5 in. of width, 2 in. of height and 1.5 in. of depth to grow into. |
|-------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Area classification** | Class II, Division 2, Group G, the whole bagging room. The electrical room, with the PLC panel, is unclassified.                                                                                                                                   |
| **Temperature**         | Unheated. Recorded 4 F to 101 F, August 2025 to July 2026.                                                                                                                                                                                         |
| **Power**               | 120 VAC control power at both controller posts.                                                                                                                                                                                                    |
| **Wiring**              | From each post to the PLC panel: one 3/4 in. conduit for control wiring and one 3/4 in. for Ethernet. The wall above the sewing heads is clear for a remote display.                                                                               |
| **Option slots**        | Two per unit. I/O expansion and the present EtherNet/IP card would use both.                                                                                                                                                                       |
| **Cleaning**            | Vacuum and dry wipe, no washdown. The enclosure has to keep dust out.                                                                                                                                                                              |

##### 5. Closest catalog configuration

| **Per machine**                | **LC-420-H-R** (hazardous location, 120 VAC supply, I/O expansion) and **one RD-23** remote display. Set F14 to about 0.6 s, once checked.                                                                                                            |
|--------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **For both machines**          | 2 x LC-420-H-R and 2 x RD-23. One SW-LC setup and backup software for the site is worth adding. No PM-4 bracket, since the posts already have mounting plates.                                                                                        |
| **What it covers**             | Requests 1, 11, 12 and 13. Request 6, if weights hold at the shorter settle delay.                                                                                                                                                                    |
| **What it still would not do** | **Four of the five Musts:** no EtherNet/IP (2), so none of the PLC tags over it (3), no correction for bin level (4), and not rated below 14 F (5). Of the Wants: no glove-friendly keys (7), product names (8), 25 recipes (9) or kg by recipe (10). |
| **Do not substitute**          | LC-420-E-R has EtherNet/IP but is not legal in that room, and is still short three tags. The TP-80 printer is for unclassified areas only.                                                                                                            |

##### 6. What to work on first

1\. **EtherNet/IP in an area-marked unit, with the three missing tags (1, 2, 3).** First because nothing we sell meets both needs today, and approval time may decide whether November 9 can be met. Meanwhile: an -H unit on Modbus TCP, through Dylan’s gateway, is the only catalog way to connect in that room now, with the USB bag log to back up the lot record. Regina has said she can’t live with the gateway, so this is a stopgap only if she agrees.

2\. **Weight control across bin level (4).** Can run alongside item 1, since it is firmware. Meanwhile: keep the bin at 60% or below and add 0.04 lb of preact on 50 lb and 25 kg. Worked through the log, that leaves 1 bag outside in each pack (of 137, 292 and 107) and puts all three averages inside the limits.

3\. **Cold rating (5).** Please put it in the same approval work as item 1 so the unit is evaluated once. It needs to be in place before the room drops below 14 F, which may be before January. Meanwhile: the unit should not run below 14 F, so they would need heat in the room or the present controllers kept ready.

4\. **Settle delay (6).** A shop check, no design work: run bags at about 0.6 s and compare with a check scale. Worth doing before November.

5\. **Gloves, names, recipe count, kg (7, 8, 9, 10).** Best designed together, since all four change the operator screen or recipe setup. These do not hold up an order. Meanwhile: check the recipe number and target on the screen before START, keep entering 55.12 lb for export, and swap recipes in and out of the ten. PLC recipe select (3) will also cut down on keypad picks.

##### 7. Open questions for the customer or for Engineering

[TABLE]

##### Engineering use

| **Disposition** |     | **Reviewed by** |     | **Date** |     |
|-----------------|-----|-----------------|-----|----------|-----|
