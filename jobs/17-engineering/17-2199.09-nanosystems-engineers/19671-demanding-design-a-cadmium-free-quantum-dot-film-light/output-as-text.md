# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Cerritos\_order\_sheet\_MkIII\_pilot.pdf

[Open the file](output/Cerritos_order_sheet_MkIII_pilot.pdf) · PDF, 47 KB

```
Coating order: Tule 2x1 Mk III tungsten film, pilot, 100 films
To Bryan Hart, Cerritos Web Coating, Line 2   |   From Vineland Soft Light Co., North Hollywood
Order no. ____________    Run date ____________    Approved ____________________
1. Mix, one pot, 6.5 kg
Add in this order
g/m² on the
web
wt% of mix
Grams for 6.5
kg
LA-40 monomer (on top of what is in the paste)
153.8
80.72
5,247
PX-629 paste, lot PX-2605, 5.02 wt% dots in LA-40 (0.237
g/m² dry dots)
4.72
2.48
161
LG-535 green phosphor, dry powder
24.0
12.60
819
N-644 red phosphor, dry powder
8.0
4.20
273
Total
190.5
100
6,500
Powder is 16.8 wt%. Warm the paste bottle to room temperature before opening and roll it 30 minutes. Paste into monomer
first, then powders, low shear, below 35 °C. Keep out of white light. Use within 8 hours of opening. If the paste is not lot
PX-2605, stop and call.
2. Film build and cut
Layer
150 µm dry, one coated layer, 190.5 g/m² total coat weight (wet is dry)
Exit side
BF-125D, matte diffuser facing OUT
LED side
BF-125C, clear. This face goes toward the blue engine
Cure
395 nm LED, 2 J/cm² at most
Cut
608.5 x 308.5 mm, ±0.5 mm, square to 0.3 mm. Bigger than the Mk II film (604 x 304); please do not use
the old stop
Layout
Two across with the 308.5 side across the web, 4 mm between (621 of your 630 mm). Pitch along the web
612.5 mm
Count
100 films. Run 33 m of good web after 12 m start-up and shut-down, 45 m in all. Send the extra films too
(about 6), marked as extras
3. Release window, read on your blue bench: film at 25 °C, blue at 5%, clear side to the blue
Low
Aim
High
CCT, K
3025
3038
3050
Duv
-0.0031
-0.0023
-0.0015
It should look too warm on your bench. Do not chase 3200 K. The film reads about 117 K higher once it is hot in the
lamp. Read five spots across a fresh strip within a minute and use the average. Both numbers must be inside.
CCT above 3050
Raise coat weight. 1% (1.9 g/m²) brings CCT down 19 K
CCT below 3025
Lower coat weight by the same rule
Coat weight wants to go outside 185
to 196 g/m²
Stop and call. The mix is wrong
CCT good, Duv outside
Stop and call. The powder ratio is off and coat weight cannot fix it
Hold point. The window is calculated. Vineland confirms or corrects it from a hand drawdown of this mix before the run.  
Confirmed by ____________   Date ____________
4. Handling, cleaning, waste
• Clean the line first. The old Mk II mix had cadmium in it. Flush pot, hoses and die, and use no Mk II leftovers. This film
goes to the EU and we will test it for cadmium.
• The dots are indium phosphide, listed as a cancer hazard. Gloves and eye protection for paste and mix. No sanding
or dry grinding of film. Read the Paxton and Torrance safety sheets before opening anything.
• Cut edges are bare and stay bare. No edge tape, no solvent wipe. Handle by the edges, wear gloves, keep flat.
• Pack flat, interleaved, in sealed dark bags with desiccant. Mark lot, coat weight, strip CCT and Duv, and position along the
web on every film.
• Waste. Leftover mix, strips, trims and wipes go in a closed, labeled drum, apart from any Mk II scrap. Nothing down the
drain. Treat as hazardous waste until it is tested.
Vineland sends LG-535, N-644 and the PX-629 paste. Cerritos supplies LA-40 and both barrier films.
```

## Tule\_MkIII\_film\_design\_report.docx

[Open the file](output/Tule_MkIII_film_design_report.docx) · Word document, 214 KB

For Christina Lucas and Jordan Watkins. Against VSL-REQ-031 rev C. October 2026.

#### 1. What we build

**Use two reds together: the old Mk I nitride, N-644, and Paxton's cadmium-free dots, PX-629.** The nitride does not fade, so it holds the color. The dots are narrower, so they win back the light Mk I lacked. Neither red meets Jordan's list alone. The blend meets every Must in our model, with thin margins on light and life.

| **Emitter layer, 150 µm dry** | **g/m²**  | **Supplied as**                                |
|-------------------------------|-----------|------------------------------------------------|
| LG-535 green phosphor         | 24.0      | dry powder, our stock                          |
| N-644 red nitride phosphor    | 8.0       | dry powder, Torrance                           |
| PX-629 red dots, dry solids   | 0.237     | 4.72 g/m² of 5 wt% paste, Paxton               |
| LA-40 acrylate, cured         | 158.3     | includes 4.5 g/m² that comes in with the paste |
| **Emitter layer**             | **190.5** | coarse powder 16.8 wt%, limit 30               |

**Rate it 6,000 hours at full drive in a 35 °C room. Do not rate it 10,000.** A film on the center line goes about 7,400 hours before it leaves 3300 K. No film with this blend exists yet: every number for it here is calculated. The same model gives Mk II within 1 lm and 3 K of the sphere reading.

#### 2. Against Jordan's list

| **Requirement**                        | **Asked**                    | **New**                   | **At 6,000 h**             | **Result**                                                               |
|----------------------------------------|------------------------------|---------------------------|----------------------------|--------------------------------------------------------------------------|
| R1 color, 35 °C room                   | 3100 to 3300 K, Duv ±0.003   | 3154 K, −0.0010           | 3268 K, +0.0005            | Met                                                                      |
| R2 SSI\[P3200\]                        | 72, would like 80            | 76                        | 76                         | Must met, 80 given up                                                    |
| R3 light, 35 °C room                   | 21,000 lm, would like 27,810 | 21,170 lm                 | 20,820 lm                  | Must met by 0.8%. Mk II level given up                                   |
| R3 light, 24 °C room, as in the sphere | same                         | 21,320 lm                 |                            | Must met by 1.5%                                                         |
| R4 film life                           | 6,000 h, would like 10,000   |                           | 7,400 h center line        | Must met on the center line, not proven for every panel. 10,000 given up |
| R5 EU RoHS                             | Compliant                    | 0.003 ppm Cd in the layer |                            | Passes by design. Paperwork not complete                                 |
| R6 strobe, 200 µs                      | under 1% left                | microseconds or faster    |                            | Met by the film. Driver not measured                                     |
| R7 one layer, Line 2                   | Yes                          | 150 µm, 16.8 wt% powder   |                            | Met                                                                      |
| R8 materials                           | under \$70 (like)            | \$67 a film               |                            | Met on material used. \$73 if a full 10 g of dots is charged             |
| R9 fit, no dark edge                   | Pocket, lip                  | 608.5 x 308.5 mm          | 3.4 mm band, 3.6 mm hidden | Met, worst case, by 0.1 mm                                               |

**What we give up is Mk II's brightness, about a quarter of the light, and that is the right thing to give up.** Mk II came back for color, not for output. There are no trim LEDs, so nobody downstream can fix a green panel, but a gaffer can always move a light closer. We still beat Mk I by about 12%. The last hours and the last SSI points cost light too. Near our recipe each extra gram of nitride costs about 390 lm and buys 1,000 to 1,500 hours:

| **N-644, g/m² (starting at 3155 K)** | **0**  | **4**  | **6**  | **7**  | **8 (ours)** | **9**  | **10** |
|--------------------------------------|--------|--------|--------|--------|--------------|--------|--------|
| Lumens, hot, 35 °C room              | 24,460 | 22,780 | 21,970 | 21,570 | 21,180       | 20,790 | 20,410 |
| Hours to 3300 K                      | 3,600  | 4,600  | 5,600  | 6,300  | 7,300        | 8,800  | 11,200 |
| SSI\[P3200\]                         | 70     | 73     | 75     | 75     | 76           | 77     | 77     |

At 7 g/m² the margin on life nearly goes. At 9 g/m² we miss 21,000 lm. Jordan, 10,000 hours is there for the taking if R3 drops to about 20,400 lm.

#### 3. Why not the others

| **Red, on its own with LG-535, at 3200 K** | **Lumens hot** | **SSI** | **Hours in color** | **Why not**                                                            |
|--------------------------------------------|----------------|---------|--------------------|------------------------------------------------------------------------|
| LC-629, Quantessa                          | 25,680         | 66      | 2,300              | Illegal in the EU at 556 ppm cadmium, and SSI too low                  |
| FR-631, Meridian                           | 27,570         | 52      | no drift seen      | Glows on after the blue stops. SSI too low. Too much powder for Line 2 |
| PX-629, Paxton                             | 24,660         | 70      | 2,800              | SSI misses 72. Even started warm it lasts 3,600 h                      |
| PX-640C, Paxton                            | 16,460         | 79      | 1,400              | Too dim, and runs near 85 °C                                           |
| N-644, Torrance                            | 19,250         | 79      | no drift seen      | Mk I again. Misses 21,000 lm                                           |
| M2-626, Mk II                              | 27,640         | 60      | 1,800              | Cadmium, SSI 60, lot discontinued                                      |

**Harold at Quantessa.** His 95 ppm divides the cadmium by the whole 550 g/m² film. RoHS counts each material that can be separated, and Rosa peeled the barrier off a spare by hand. In the emitter layer, 0.20 g/m² is 280 ppm. And 0.20 is not enough: reaching 3200 K takes 0.40 g/m², which is 556 ppm against a limit of 100. The most LC-629 we could legally use is 0.073 g/m², and topped up with nitride that gives about 20,100 lm. Exemption 39 does not rescue it. It covers displays, not luminaires, and as I know it the display part, 39(a), ended in November 2025. Our compliance adviser should confirm that date. A RoHS letter from Quantessa would not move the responsibility off us. Let the 250 g hold lapse.

**Meridian.** It is bright because its red is a set of narrow lines, but that red comes from manganese, which keeps glowing for around 8 ms. Their sheet does not mention it; the figure is from the literature. At 200 µs about 37% of the visible light would still be leaving the lens, against 1% allowed, so on the VFX stage every strobe frame would carry a red tail. It also needs 130 g/m² of powder, a 317 µm layer at Bryan's 30 wt% limit, where his line stops at 200.

#### 4. How long it lasts

(picture)

Left: Rosa's PX-629 coupons, by coupon temperature. Right: CCT over life. Shading runs from a 1% heavy coat with dots ageing 15% slowly to a 1% light coat with dots ageing 15% fast.

**The film runs hot.** In a 35 °C room it averages 75 °C and peaks at 78 °C, about 4 °C above Mk II, because this blend turns more blue into heat. I scaled Jordan's August runs by the heat made in the film.

**The dots fade at about 2.9% per 1,000 hours at that temperature.** I fitted Rosa's coupons on their own temperature, 6 °C over the drawer (12 °C at double blue), and left out the 95 °C drawer. There the barrier laminate browns and even the green phosphor loses light. That is another failure, and it would bend the fit. LG-535 and N-644 show no loss in the other drawers.

**We start warm on purpose.** Fresh dots brighten 2 to 3% in the first week, taking the panel from 3154 to about 3136 K. It then climbs through 3200 K near 3,000 hours. It drifts at about a quarter of Mk II's rate, and Duv stays within ±0.0013 of neutral for the rated life.

**How sure I am.** With coating and bench scatter only, 95% of films make 6,000 hours. Add what I do not know about film temperature and fade rate and that falls to about 79%, with 96% reaching 5,000. If a light coat, fast fade and straight-line decay all land on one film, it leaves at 5,100. Those unknowns are my own estimates. So print 6,000 hours as a projected rating, and agree to swap a film that drifts early. In a 24 °C room the same film should last more than twice as long. The fit also runs four times past the last reading. Browning is absent at 81 °C to 1,512 hours, which is encouraging but is not proof at 76 °C for 6,000.

#### 5. Build, cut and release color

| **Item**                  | **Value**                                                                                                                                                   |
|---------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Stack, exit to LED        | BF-125D, matte diffuser out / 150 µm emitter layer / BF-125C, clear. 400 µm and 548 g/m² in all                                                             |
| Cut                       | 608.5 x 308.5 mm, ±0.5 mm (Mk II was 604 x 304)                                                                                                             |
| Wall gap, hot, worst side | 1.6 mm, needs 1.5                                                                                                                                           |
| Edge dead band at 6,000 h | 3.0 mm at Rosa's strip temperature, about 3.4 mm at ours. 3.6 mm is hidden on the worst side. Mk II hid as little as 1.3 mm, which is why its frames showed |
| Cerritos release window   | CCT 3025 to 3050 K, aim 3038. Duv −0.0031 to −0.0015, aim −0.0023                                                                                           |
| Coat weight               | 1% more lowers CCT by 19 K. His whole ±1% is about a fifth of the color window                                                                              |
| Cost for 100 films        | \$6,660 materials, plus \$2,080 coating: \$87 a film. LA-40 price is my guess at \$25/kg                                                                    |

**The release color is 3038 K, not 3200 K.** On Bryan's bench the film is at 25 °C, the dots are more efficient, and it reads about 117 K lower than in a hot lamp. A roll released at 3200 K there would be out of limits hot, at about 3325 K.

#### 6. Before the pilot runs

1.  **Order 10 g of PX-629 (lot PX-2605) and the N-644 now.** Paxton needs three weeks, so dots arrive in early November and the Cerritos run follows. The run uses 8.1 g.

2.  **Make one hand drawdown of this exact mix from our PX-629 sample**, if enough is left (about 1 g of paste a film). Read it at 25 °C, then two hours in a Tule with thermocouples, in the sphere. It checks the 117 K step, the lumens and the film temperature, and it is the real thing Angela can see this month. The model reads the nitride film about 1% above Mk I's 19,100 lm, so the 21,000 lm margin could vanish.

3.  **Put the PX-629 coupons back in the 75 °C and double-blue 60 °C drawers** and run to at least 3,000 hours, with LG-535 beside them to catch browning.

4.  **Put a photodiode on the lens for R6.** The film is fast enough. The driver's own turn-off has not been shown to me.

5.  **Finish the RoHS file before anything goes to Dublin.** We hold Paxton's lot certificate for three metals. We still need declarations for all ten RoHS substances on LG-535, N-644, LA-40 and both barrier films, a cadmium test on the coated layer, the same for the rest of the luminaire, and a signed EU declaration of conformity.

6.  **Read every pilot film on our own blue bench** and keep those within 25 K of 3038. Expect about one in twenty to fail. The run yields about six extras.

#### 7. The 40 old Mk II films

Keep them out of the trash, off new panels and out of Dublin. Each holds about 19 mg of cadmium, 0.76 g across all 40. That is 188 mg/kg of film, above California's 100 mg/kg total limit, so they are hazardous waste here once we discard them. They may fail the federal leach test too. Have Angela send them whole, flat and individually bagged, with serial numbers and rough hours. Do not cut or grind them. Rosa should read color and edge band on each, because they are the only field ageing data we have. Keep four sealed and labeled as references. Send the rest, about 4 kg, out through a licensed hazardous waste hauler with a manifest. Our safety lead should confirm the storage time limit and who counts as the generator, us or Ballona, before they ship.

#### Appendix. Floyd's sell sheet, line by line

Nothing below should go to the printer until the pilot has been in the sphere. Legal points are from my own knowledge and need a compliance check.

| **Line**                                                                   | **Verdict**               | **Print this**                                                         | **Why**                                                                                                                     |
|----------------------------------------------------------------------------|---------------------------|------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------|
| Headline: "Tungsten, reinvented. The non-toxic quantum dot soft light."    | Change                    | "Tungsten, reinvented. The cadmium-free quantum dot soft light."       | The dots are indium phosphide, classed in the EU as a presumed human carcinogen. "Cadmium-free" waits for line 2            |
| 1\. Non-toxic, safe for crew, cast and kids                                | Cannot print              | Nothing                                                                | Same reason. Sealed in film is not the same as non-toxic, and we have no safety study                                       |
| 2\. Cadmium-free                                                           | Print with one word added | "Cadmium-free film"                                                    | True: 2 ppm in the dots, 0.003 ppm in the layer. Hold until the other suppliers' letters are in                             |
| 3\. RoHS compliant                                                         | Not yet                   | "RoHS compliant", once the declaration is signed                       | The film passes by design. The claim covers the whole luminaire, and the file is not finished                               |
| 4\. 10,000-hour color-stable film                                          | Cannot print              | "6,000-hour rated film life, projected, at full drive in a 35 °C room" | It drifts out near 7,400 h. At 10,000 h it would be near 3360 K                                                             |
| 5\. All the brightness of Mk II at the same 240 W                          | Cannot print              | "21,000 lumens at 240 W", after the sphere                             | False. 21,320 against 27,810 lm, 23% less                                                                                   |
| 6\. SSI 80+ for true tungsten skin tones                                   | Cannot print              | "SSI 75 (P3200)", after the sphere                                     | Calculated at 76. Drop the skin tone promise                                                                                |
| 7\. 20% more light per watt than phosphor-only Mk I                        | Change                    | "10% more light than Mk I at 240 W", after the sphere                  | Calculated at 12% on 19,100 lm. Confirm Mk I also drew 240 W                                                                |
| 8\. No California warning label required                                   | Cannot print              | Nothing                                                                | Indium phosphide is on the Proposition 65 list. Whether a label is needed depends on exposure, and nobody has assessed it   |
| Footer: designed and assembled in North Hollywood, film coated in Cerritos | Print                     | As written                                                             | Coating is right. Jordan to confirm final assembly is done here. Do not shorten it to "Made in USA" or "Made in California" |

## Tule\_MkIII\_film\_workbook.xlsx

[Open the file](output/Tule_MkIII_film_workbook.xlsx) · Excel workbook, 551 KB

**Sheet: Read me**

- Tule Mk III film workbook
- For Olivia. This runs your v3 photon balance in live formulas, then adds film heat, ageing, cut size, RoHS and the Cerritos batch.
- To try a film: change the yellow loads on Recipe. The design columns, life, bench color, batch and Summary all follow. Or use the SCRATCH column at the far right of Model.
- To hit a target color: Goal Seek or Solver on SCRATCH, changing LG-535 and PX-629 with N-644 held, until CCT and Duv land.
- Colors: yellow = input. Green = result. Grey = pasted from a script run (life of the alternatives, corners, Monte Carlo), so it does not move when you change the recipe.
- What I changed or added to v3
- 1. Film temperature is not the Mk II number plus 35 C room. The new film makes more heat, so it runs about 4 C hotter than Mk II: 74.7 C mean, 78.5 C at the hottest point (Film temp).
- 2. Ageing is fitted on coupon temperature, not drawer temperature, and leaves out the 95 C drawer (Ageing fit).
- 3. Fresh dots brighten 2 to 3% in the first week. The life run starts from day 0 and includes it (Life).
- 4. The aged film makes more heat and runs about 1 C hotter by 6000 h. That is in the Life sheet and takes about 400 h off.
- 5. Mk III is released on a bench with the film at 25 C, where it reads about 117 K lower, so redder, than in a hot panel (Tolerance).
- Open, for you to check
- a. No N-644 plus PX-629 film has been coated yet. Every blend number is the model, not a reading.
- b. Rosa's PX-629 coupons stop at 1512 h, at most 4% below day 0. Life rests on the fit carrying on to 14% below day 0. Please put the 60 C 2x and 75 C coupons back (shelf C).
- c. Laminate browning: seen at 95 C, not at 75 C. Rate near 76 C film temperature is unknown.
- d. The 8.5 ms decay of FR-631, the PET expansion, the edge activation energy and the LA-40 price are mine, not from the file.
- e. The model reads 1% high on the nitride film against Mk I, so treat the 21,000 lm margin as thin.
- Sheets: Summary, Recipe, Model, Life, Compare, Tolerance, Geometry, Compliance, Cost &amp; batch, Film temp, Ageing fit. Comp, SSI and Locus are the working parts. Spectra, Absorption, CIE, Emitters and Coupons are copies of the source data.

**Sheet: Summary**

| Tule Mk III tungsten film: where it lands |   |   |   |   |
|---|---|---|---|---|
| Live from the model. Full drive, 35 C room unless noted. |   |   |   |   |
| Req | Asked | New | At 6,000 h | Met? |
| R1 CCT | 3100 to 3300 K | 3154.22 | 3268.22 | yes |
| R1 Duv | +/-0.003 | -0.001 | 0.0005 | yes |
| R2 SSI\[P3200\] | 72, would like 80 | 76 | 76 | must yes, like no |
| R3 lumens, 35 C room | 21,000, would like Mk II | 21172.1 | 20822.9 | must yes, like no |
| R3 lumens, 24 C room as in the sphere | 21,000 | 21320.4 |   | yes |
| R4 life, h, center line | 6,000, would like 10,000 | 7424.91 |   | must yes on center line, like no |
| R5 cadmium in emitter layer, ppm | under 100 | 0.0026 |   | yes, paperwork open |
| R7 powder, wt% | 30 max | 16.7988 |   | yes |
| R8 materials per film, USD | under 70 (like) | 66.5984 |   | yes |
| R9 hidden edge, worst side, vs band, mm | band under lip | 3.5604 | 3.4214 | yes |
| Checks against measurement |   |   |   |   |
|   | Model | Measured | Difference |   |
| Mk II lumens | 27809.1 | 27810 | -0.8853 |   |
| Mk II CCT | 3175.6 | 3178 | -2.3974 |   |
| Mk II SSI | 59 | 59 | 0 |   |
| N-644 film (Mk I type) lumens | 19253.3 | 19100 | 153.324 |   |
| Cerritos bench aim, CCT and Duv |   | 3037.64 | -0.0023 |   |

**Sheet: Recipe**

| Recipe, film build and powder check |   |   |   |   |
|---|---|---|---|---|
| Yellow cells are inputs. Change the loads here and every design column in Model, Life, Summary and Cost follows. |   |   |   |   |
| Item | g/m2 dry solids | Density g/cm3 | Volume, um | Note |
| LG-535 green phosphor | 24 | 6.7 | 3.5821 | dry powder, on our shelf |
| N-644 nitride red phosphor | 8 | 3.2 | 2.5 | dry powder, Torrance |
| PX-629 cadmium-free dots, dry solids | 0.237 | 4.6 | 0.0515 | supplied as paste, see below |
| Cured LA-40 acrylate, total | 158.253 | 1.1 | 143.866 | fills the rest of the layer |
| Emitter layer | 190.49 |   | 150 |   |
| Dry layer thickness, um | 150 | Line 2 range 120 to 200 um. Same as Mk II, so the 2.6 path factor still applies. |   |   |
| PX paste solids, wt% | 5.02 | lot PX-2605 certificate |   |   |
| Mix by weight |   |   |   |   |
| Pot | g/m2 | wt% of mix |   |   |
| LA-40 monomer added | 153.769 | 80.7228 |   |   |
| PX-629 paste | 4.7211 | 2.4784 |   |   |
| LG-535 | 24 | 12.5991 |   |   |
| N-644 | 8 | 4.1997 |   |   |
| Total coat weight | 190.49 | 100 |   |   |
| Coarse powder, wt% of mix | 16.7988 | OK, limit 30 |   |   |
| Stack, exit side to LED side |   |   |   |   |
| Layer | um | g/m2 |   |   |
| BF-125D barrier, matte diffuser facing out (exit) | 125 | 184 |   |   |
| Emitter layer | 150 | 190.49 |   |   |
| BF-125C barrier, clear, faces LEDs | 125 | 174 |   |   |
| Film | 400 | 548.49 | pocket takes 800 um |   |

**Sheet: Model**

| Photon balance, one column per case |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Steps follow O. Bell film\_model\_notes\_v3. Yellow = input. Film temperature is found by passing the heat through four times. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Row | Unit | Mk II check, 60 C | Mk II at run 2 conditions | Design, new, hot, 35 C room | Design, new, hot, 24 C room (sphere) | Design on Cerritos bench, 25 C film | Design aged 0 h | Design aged 100 h | Design aged 200 h | Design aged 500 h | Design aged 1000 h | Design aged 1500 h | Design aged 2000 h | Design aged 2500 h | Design aged 3000 h |
| Inputs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Room temperature (blank if film temperature is fixed) | C |   |   | 35 | 24 |   | 35 | 35 | 35 | 35 | 35 | 35 | 35 | 35 | 35 |
| Fixed film temperature | C | 60 | 59.8867 |   |   | 25 |   |   |   |   |   |   |   |   |   |
| Load LG-535 | g/m2 | 24.6 | 24.6 | 24 | 24 | 24 | 24 | 24 | 24 | 24 | 24 | 24 | 24 | 24 | 24 |
| Load M2-626 | g/m2 | 0.246 | 0.246 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Load LC-629 | g/m2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Load PX-629 | g/m2 | 0 | 0 | 0.237 | 0.237 | 0.237 | 0.237 | 0.237 | 0.237 | 0.237 | 0.237 | 0.237 | 0.237 | 0.237 | 0.237 |
| Load PX-640C | g/m2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Load N-644 | g/m2 | 0 | 0 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 |
| Load FR-631 | g/m2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Relative light out LG-535, 1 = day 0 |   | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Relative light out M2-626, 1 = day 0 |   | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Relative light out LC-629, 1 = day 0 |   | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Relative light out PX-629, 1 = day 0 |   | 1 | 1 | 1 | 1 | 1 | 1 | 1.0229 | 1.0221 | 1.0136 | 0.9992 | 0.9849 | 0.9707 | 0.9567 | 0.9428 |
| Relative light out PX-640C, 1 = day 0 |   | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Relative light out N-644, 1 = day 0 |   | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Relative light out FR-631, 1 = day 0 |   | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Absorption |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Optical load LG-535 |   | 1.779 | 1.779 | 1.7356 | 1.7356 | 1.7356 | 1.7356 | 1.7356 | 1.7356 | 1.7356 | 1.7356 | 1.7356 | 1.7356 | 1.7356 | 1.7356 |
| Optical load M2-626 |   | 0.8841 | 0.8841 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Optical load LC-629 |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Optical load PX-629 |   | 0 | 0 | 0.4582 | 0.4582 | 0.4582 | 0.4582 | 0.4582 | 0.4582 | 0.4582 | 0.4582 | 0.4582 | 0.4582 | 0.4582 | 0.4582 |
| Optical load PX-640C |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Optical load N-644 |   | 0 | 0 | 0.7093 | 0.7093 | 0.7093 | 0.7093 | 0.7093 | 0.7093 | 0.7093 | 0.7093 | 0.7093 | 0.7093 | 0.7093 | 0.7093 |
| Optical load FR-631 |   | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Total optical load S |   | 2.663 | 2.663 | 2.9031 | 2.9031 | 2.9031 | 2.9031 | 2.9031 | 2.9031 | 2.9031 | 2.9031 | 2.9031 | 2.9031 | 2.9031 | 2.9031 |
| Blue photons absorbed | W nm | 63260.8 | 63260.8 | 64272.9 | 64272.9 | 64272.9 | 64272.9 | 64272.9 | 64272.9 | 64272.9 | 64272.9 | 64272.9 | 64272.9 | 64272.9 | 64272.9 |
| Blue left over, before box loss | W | 10.4607 | 10.4607 | 8.2282 | 8.2282 | 8.2282 | 8.2282 | 8.2282 | 8.2282 | 8.2282 | 8.2282 | 8.2282 | 8.2282 | 8.2282 | 8.2282 |
| Green reabsorption load |   | 0.2043 | 0.2043 | 0.4219 | 0.4219 | 0.4219 | 0.4219 | 0.4219 | 0.4219 | 0.4219 | 0.4219 | 0.4219 | 0.4219 | 0.4219 | 0.4219 |
| Fraction of green reabsorbed |   | 0.1848 | 0.1848 | 0.3442 | 0.3442 | 0.3442 | 0.3442 | 0.3442 | 0.3442 | 0.3442 | 0.3442 | 0.3442 | 0.3442 | 0.3442 | 0.3442 |
| Film temperature |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pass 1, film mean | C | 60 | 59.8867 | 70.6867 | 59.6867 | 25 | 70.6867 | 70.6867 | 70.6867 | 70.6867 | 70.6867 | 70.6867 | 70.6867 | 70.6867 | 70.6867 |
| Pass 1, green photons made | W nm | 38963.5 | 38964.4 | 35334.6 | 35430.1 | 35735.1 | 35334.6 | 35334.6 | 35334.6 | 35334.6 | 35334.6 | 35334.6 | 35334.6 | 35334.6 | 35334.6 |
| Pass 1, heat in film | W | 43.3859 | 43.3781 | 51.1009 | 50.2617 | 47.5704 | 51.1009 | 50.7439 | 50.7564 | 50.8892 | 51.1137 | 51.3364 | 51.5573 | 51.7763 | 51.9934 |
| Pass 2, film mean | C | 60 | 59.8867 | 74.5476 | 63.1281 | 25 | 74.5476 | 74.3691 | 74.3754 | 74.4418 | 74.5541 | 74.6654 | 74.7758 | 74.8853 | 74.9938 |
| Pass 2, green photons made | W nm | 38963.5 | 38964.4 | 35297.5 | 35403.6 | 35735.1 | 35297.5 | 35299.3 | 35299.2 | 35298.6 | 35297.5 | 35296.4 | 35295.3 | 35294.3 | 35293.3 |
| Pass 2, heat in film | W | 43.3859 | 43.3781 | 51.3955 | 50.524 | 47.5704 | 51.3955 | 51.0285 | 51.0414 | 51.178 | 51.4088 | 51.6375 | 51.8643 | 52.089 | 52.3116 |
| Pass 3, film mean | C | 60 | 59.8867 | 74.6949 | 63.2592 | 25 | 74.6949 | 74.5114 | 74.5179 | 74.5862 | 74.7015 | 74.8159 | 74.9293 | 75.0416 | 75.1529 |
| Pass 3, green photons made | W nm | 38963.5 | 38964.4 | 35296.1 | 35402.6 | 35735.1 | 35296.1 | 35297.9 | 35297.8 | 35297.2 | 35296.1 | 35295 | 35293.9 | 35292.8 | 35291.7 |
| Pass 3, heat in film | W | 43.3859 | 43.3781 | 51.4068 | 50.534 | 47.5704 | 51.4068 | 51.0395 | 51.0524 | 51.1891 | 51.42 | 51.6489 | 51.8758 | 52.1006 | 52.3234 |
| Pass 4, film mean | C | 60 | 59.8867 | 74.7005 | 63.2642 | 25 | 74.7005 | 74.5169 | 74.5234 | 74.5917 | 74.7072 | 74.8216 | 74.935 | 75.0474 | 75.1588 |
| Pass 4, green photons made | W nm | 38963.5 | 38964.4 | 35296.1 | 35402.6 | 35735.1 | 35296.1 | 35297.8 | 35297.8 | 35297.1 | 35296 | 35294.9 | 35293.8 | 35292.7 | 35291.7 |
| Pass 4, heat in film | W | 43.3859 | 43.3781 | 51.4072 | 50.5343 | 47.5704 | 51.4072 | 51.0399 | 51.0528 | 51.1895 | 51.4204 | 51.6494 | 51.8762 | 52.1011 | 52.3238 |
| Film mean used | C | 60 | 59.8867 | 74.7008 | 63.2644 | 25 | 74.7008 | 74.5172 | 74.5236 | 74.5919 | 74.7074 | 74.8218 | 74.9353 | 75.0477 | 75.159 |
| QY LG-535 at film temperature |   | 0.922 | 0.922 | 0.9186 | 0.9213 | 0.93 | 0.9186 | 0.9186 | 0.9186 | 0.9186 | 0.9186 | 0.9185 | 0.9185 | 0.9185 | 0.9185 |
| QY M2-626 at film temperature |   | 0.859 | 0.8591 | 0.8418 | 0.8551 | 0.9 | 0.8418 | 0.8421 | 0.842 | 0.842 | 0.8418 | 0.8417 | 0.8416 | 0.8414 | 0.8413 |
| QY LC-629 at film temperature |   | 0.8123 | 0.8124 | 0.788 | 0.8069 | 0.87 | 0.788 | 0.7883 | 0.7883 | 0.7882 | 0.788 | 0.7878 | 0.7876 | 0.7874 | 0.7872 |
| QY PX-629 at film temperature |   | 0.7692 | 0.7695 | 0.7396 | 0.7626 | 0.84 | 0.7396 | 0.74 | 0.74 | 0.7398 | 0.7396 | 0.7394 | 0.7391 | 0.7389 | 0.7387 |
| QY PX-640C at film temperature |   | 0.657 | 0.6573 | 0.6222 | 0.6492 | 0.74 | 0.6222 | 0.6226 | 0.6226 | 0.6225 | 0.6222 | 0.6219 | 0.6217 | 0.6214 | 0.6211 |
| QY N-644 at film temperature |   | 0.8808 | 0.8808 | 0.8731 | 0.879 | 0.9 | 0.8731 | 0.8732 | 0.8732 | 0.8732 | 0.8731 | 0.8731 | 0.873 | 0.873 | 0.8729 |
| QY FR-631 at film temperature |   | 0.9467 | 0.9468 | 0.9411 | 0.9456 | 0.96 | 0.9411 | 0.9412 | 0.9412 | 0.9412 | 0.9411 | 0.9411 | 0.941 | 0.941 | 0.9409 |
| Green photons made | W nm | 38963.5 | 38964.4 | 35296.1 | 35402.6 | 35735.1 | 35296.1 | 35297.8 | 35297.8 | 35297.1 | 35296 | 35294.9 | 35293.8 | 35292.7 | 35291.7 |
| Light leaving the film, after box loss |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Blue | W | 9.4146 | 9.4146 | 7.4054 | 7.4054 | 7.4054 | 7.4054 | 7.4054 | 7.4054 | 7.4054 | 7.4054 | 7.4054 | 7.4054 | 7.4054 | 7.4054 |
| LG-535 | W | 51.7274 | 51.7286 | 37.6957 | 37.8094 | 38.1645 | 37.6957 | 37.6976 | 37.6975 | 37.6968 | 37.6956 | 37.6944 | 37.6933 | 37.6921 | 37.691 |
| M2-626 | W | 34.8107 | 34.8164 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| LC-629 | W | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

… (15 more rows and more columns in the original file)

**Sheet: Life**

| Life of the design at full drive, 35 C room |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Marches the dot loss forward step by step at the film temperature of the aged film. Color and lumens come back from Model. |   |   |   |   |   |   |   |   |   |
| Hours | Film mean, C | k, per h | Loss integral | PX-629 relative light out | CCT, K | Duv | Lumens | SSI | R1 held? |
| 0 | 74.7008 | 0 | 0 | 1 | 3154.22 | -0.001 | 21172.1 | 76 | yes |
| 100 | 74.5172 | 0 | 0.0029 | 1.0229 | 3136.1 | -0.0013 | 21230.2 | 76 | yes |
| 200 | 74.5236 | 0 | 0.0057 | 1.0221 | 3136.74 | -0.0013 | 21228.2 | 76 | yes |
| 500 | 74.5919 | 0 | 0.0143 | 1.0136 | 3143.46 | -0.0012 | 21206.5 | 76 | yes |
| 1000 | 74.7074 | 0 | 0.0286 | 0.9992 | 3154.87 | -0.001 | 21170 | 76 | yes |
| 1500 | 74.8218 | 0 | 0.043 | 0.9849 | 3166.3 | -0.0009 | 21133.9 | 76 | yes |
| 2000 | 74.9353 | 0 | 0.0575 | 0.9707 | 3177.71 | -0.0007 | 21098 | 76 | yes |
| 2500 | 75.0477 | 0 | 0.072 | 0.9567 | 3189.1 | -0.0006 | 21062.5 | 76 | yes |
| 3000 | 75.159 | 0 | 0.0867 | 0.9428 | 3200.48 | -0.0004 | 21027.2 | 76 | yes |
| 3500 | 75.2693 | 0 | 0.1015 | 0.929 | 3211.83 | -0.0002 | 20992.4 | 76 | yes |
| 4000 | 75.3786 | 0 | 0.1163 | 0.9153 | 3223.16 | -0.0001 | 20957.8 | 76 | yes |
| 4500 | 75.4869 | 0 | 0.1312 | 0.9017 | 3234.45 | 0.0001 | 20923.6 | 76 | yes |
| 5000 | 75.594 | 0 | 0.1462 | 0.8883 | 3245.74 | 0.0002 | 20889.7 | 76 | yes |
| 5500 | 75.7002 | 0 | 0.1613 | 0.875 | 3257 | 0.0004 | 20856.1 | 76 | yes |
| 6000 | 75.8052 | 0 | 0.1765 | 0.8618 | 3268.22 | 0.0005 | 20822.9 | 76 | yes |
| 6500 | 75.9092 | 0 | 0.1918 | 0.8487 | 3279.41 | 0.0007 | 20790 | 77 | yes |
| 7000 | 76.0121 | 0 | 0.2071 | 0.8358 | 3290.56 | 0.0009 | 20757.5 | 77 | yes |
| 7500 | 76.114 | 0 | 0.2226 | 0.823 | 3301.67 | 0.001 | 20725.3 | 77 | NO |
| 8000 | 76.2147 | 0 | 0.2381 | 0.8103 | 3312.73 | 0.0012 | 20693.4 | 77 | NO |
| 8500 | 76.3144 | 0 | 0.2537 | 0.7978 | 3323.76 | 0.0013 | 20661.9 | 77 | NO |
| 9000 | 76.413 | 0 | 0.2694 | 0.7854 | 3334.73 | 0.0015 | 20630.7 | 77 | NO |
| 9500 | 76.5106 | 0 | 0.2851 | 0.7731 | 3345.67 | 0.0016 | 20599.9 | 77 | NO |
| 10000 | 76.607 | 0 | 0.301 | 0.7609 | 3356.56 | 0.0018 | 20569.4 | 77 | NO |
| Hours to 3300 K, center line |   |   |   |   | 7424.91 |   |   |   |   |
| Rated life, h |   |   |   |   | 6000 |   |   |   |   |
| CCT moves up as the red dots fade; 3300 K is reached long before the Duv limit. The film starts warm on purpose, so it passes 3200 K near 3000 h. |   |   |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: Compare**

| The reds side by side |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Colors solved to 3200 K and Duv 0 at each film's own temperature, 35 C room, except the two blends (3155 K, -0.001). Loads pasted from the solver; lumens, SSI and cadmium are live. |   |   |   |   |   |   |   |   |   |
| Red | LG-535 g/m2 | Red g/m2 | N-644 added g/m2 | Film mean C | Lumens | SSI | Cd in emitter layer, ppm | Hours to leave R1 | Verdict |
| M2-626 | 24.5457 | 0.2458 | 0 | 71.0678 | 27636.8 | 60 | 555.9 | 1756 | Out. Cadmium, and the lot is discontinued |
| LC-629 | 23.8496 | 0.3979 | 0 | 73.1284 | 25675.7 | 66 | 558.479 | 2262 | Out. Over the RoHS limit in the emitter layer |
| PX-629 | 23.1809 | 0.5637 | 0 | 74.9291 | 24664.6 | 70 | 0 | 2808 | Out alone. SSI under 72, half the life needed |
| PX-640C | 15.4418 | 1.3604 | 0 | 84.585 | 16461.6 | 79 | 0 | 1414 | Out. Far too dim |
| N-644 | 24.9887 | 13.4962 | 0 | 74.3936 | 19253.3 | 79 | 0 | no drift seen | Out alone. Misses 21,000 lm |
| FR-631 | 21.6408 | 107.873 | 0 | 68.6216 | 27569.5 | 52 | 0 | no drift seen | Out. Red glows for milliseconds, SSI low, too much powder for Line 2 |
| LC-629 at RoHS ceiling + N-644 | 24.5679 | 0.073 | 11.2048 | 74.2786 | 20101.5 | 77 | 98.3704 | 12582 | Out. Legal only at a trace load, and then too dim |
| PX-629 + N-644 (chosen) | 24 | 0.237 | 8 | 74.7008 | 21172.1 | 76 | 0.0026 | 7424.91 | Go |
| FR-631 powder check: grams of powder per m2 at 3200 K |   |   |   |   | 129.514 |   |   |   |   |
| Thickness needed to stay at 30 wt% powder, um (Line 2 max 200) |   |   |   |   | 317.183 |   |   |   |   |
| FR-631 share of visible light left at 200 us, % |   |   |   | 8.5 | 37.1041 | limit 1%. E16 is the decay time in ms, a literature value for Mn4+ fluorides; the Meridian sheet gives none |   |   |   |
| Trading light for life: N-644 load | LG-535 | PX-629 | N-644 | Film mean C | Lumens, 35 C room | SSI |   | Hours to 3300 K | Start 3155 K, Duv -0.001 |
| 0 g/m2 | 22.9117 | 0.5735 | 0 | 75.0526 | 24460.6 | 70 |   | 3572 |   |
| 2 g/m2 | 23.1971 | 0.4887 | 2 | 74.9591 | 23608.1 | 72 |   | 4015 |   |
| 4 g/m2 | 23.4767 | 0.4044 | 4 | 74.8702 | 22775.9 | 73 |   | 4646 |   |
| 6 g/m2 | 23.75 | 0.3205 | 6 | 74.7844 | 21965.3 | 75 |   | 5623 |   |
| 7 g/m2 | 23.8842 | 0.2786 | 7 | 74.7414 | 21569.1 | 75 |   | 6345 |   |
| 8 g/m2 | 24.0166 | 0.2369 | 8 | 74.7002 | 21177.4 | 76 |   | 7344 |   |
| 9 g/m2 | 24.1473 | 0.1952 | 9 | 74.6585 | 20791.9 | 77 |   | 8815 |   |
| 10 g/m2 | 24.2761 | 0.1537 | 10 | 74.6185 | 20411 | 77 |   | 11207 |   |
| Grey = pasted from the script run, not live. |   |   |   |   |   |   |   |   |   |

**Sheet: Tolerance**

| What moves the number, and the release window |   |   |   |   |   |
|---|---|---|---|---|---|
| Coat weight | CCT hot, 35 C room | Duv hot | CCT on bench | Duv on bench | Lumens hot |
| -2% | 3194.75 | -0.0017 | 3076.04 | -0.003 | 21215.3 |
| -1% | 3174.2 | -0.0014 | 3056.58 | -0.0027 | 21194.1 |
| nominal | 3154.22 | -0.001 | 3037.64 | -0.0023 | 21172.1 |
| +1% | 3134.76 | -0.0007 | 3019.18 | -0.002 | 21149.4 |
| +2% | 3115.82 | -0.0004 | 3001.19 | -0.0017 | 21125.8 |
| Bench K per 1% coat weight |   |   | -18.6974 |   |   |
| Hot CCT minus bench CCT, K |   |   | 116.584 |   |   |
| Release window written on the order |   |   |   |   |   |
|   | Low | Aim | High |   |   |
| Bench CCT, K | 3025 | 3037.64 | 3050 |   |   |
| Bench Duv | -0.0031 | -0.0023 | -0.0015 |   |   |
| Corners, hours to leave R1 (pasted from the script) |   |   |   |   |   |
| Nominal |   |   | 7400 |   |   |
| Straight-line decay instead of exponential |   |   | 6600 |   |   |
| Dots age 15% faster than fitted |   |   | 6400 |   |   |
| Coat weight 1% light |   |   | 6500 |   |   |
| Coat weight 1% heavy |   |   | 8300 |   |   |
| Light coat, fast ageing and straight line together |   |   | 5100 |   |   |
| Same film at 24 C room, center line |   |   | 15900 |   |   |
| Share of films still inside R1 (Monte Carlo, 40,000 films, pasted) |   |   |   |   |   |
| Case | 4,000 h | 5,000 h | 6,000 h | 7,000 h | 10,000 h |
| All uncertainties, films screened | 0.997 | 0.963 | 0.792 | 0.489 | 0.023 |
| All uncertainties, no screening | 0.992 | 0.955 | 0.78 | 0.487 | 0.025 |
| Coating and bench scatter only, films screened | 0.999 | 0.999 | 0.947 | 0.48 | 0 |
| Spreads used, one sigma unless stated. Strip lands anywhere in the +/-12 K window; bench repeat 4 K (their +/-8 K taken as two sigma); coat weight 0.5% (their +/-1% taken as two sigma); bench-to-hot model offset 5 K; film temperature 2 C; ageing rate 8%; half the runs decay as a straight line … |   |   |   |   |   |

**Sheet: Geometry**

| Cut size against pocket and aperture |   |   |   |
|---|---|---|---|
| Drawing T21-114 rev B. All worst cases added straight, mm. |   |   |   |
|   | Long side | Short side | Source |
| Pocket | 614 | 314 | T21-114 |
| Aperture | 600 | 300 | T21-114 |
| Drawing tolerance, +/- | 0.2 | 0.2 | T21-114 |
| Cut size, nominal | 608.5 | 308.5 | CHOSEN |
| Cut tolerance, +/- | 0.5 | 0.5 | Cerritos |
| Off center, up to | 0.5 | 0.5 | T21-114 note 2 |
| PET expansion, per C | 0 | 0 | handbook value, assumed |
| Film above cutting temperature, C | 52 | 52 | 77 C aged film, cut at 25 C |
| Growth when hot | 0.6328 | 0.3208 |   |
| Wall gap hot, nominal, per side | 2.4336 | 2.5896 |   |
| Wall gap hot, worst side | 1.5836 | 1.7396 | needs 1.5 (note 3) |
| Film hidden under the lip, nominal | 4.5664 | 4.4104 |   |
| Film hidden under the lip, worst side | 3.7164 | 3.5604 |   |
| Edge dead band |   |   |   |
| Band at strip temperature (66 C), mm per root hour | 0.0391 | Rosa strips |   |
| Hours | 6000 |   |   |
| Band at 66 C | 3.0287 | mm |   |
| Film edge temperature, C | 72 | coolest corner 71, edge rows about 74, less outside the light |   |
| Activation energy for oxygen creeping in, eV | 0.41 | typical for acrylate, assumed |   |
| Band at edge temperature | 3.4214 | mm |   |
| Hidden from the aperture at rated life, worst side? | yes |   |   |
| Old Mk II cut, 604 x 304: worst side hidden | 1.3 | which is why the returns show dark frames after 1 to 2 years |   |
| Nesting on Line 2 |   |   |   |
| Usable width, mm | 630 |   |   |
| Two across, short side across the web, 4 mm between | 621 |   |   |
| Fits? | yes |   |   |
| Pitch along the web, mm | 612.5 |   |   |

**Sheet: Compliance**

| Cadmium and RoHS arithmetic |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| RoHS counts each homogeneous material. The barrier film peels off the layer, so the emitter layer stands alone. Limit 100 ppm Cd. |   |   |   |   |   |   |   |
| Film | Dots g/m2 | Cd in solids | Cd mg/m2 | Layer g/m2 | ppm in layer (the test) | ppm over whole 550 g film (not the test) | Passes? |
| LC-629 at Harold's 0.20 g/m2 | 0.2 | 0.26 | 52 | 186 | 279.57 | 94.5455 | NO |
| LC-629 at the load 3200 K needs | 0.3979 | 0.26 | 103.454 | 186 | 556.204 | 188.098 | NO |
| LC-629, most that stays legal | 0.0731 | 0.26 | 19 | 190 | 100 | 34.5455 | yes |
| Mk II, as built | 0.246 | 0.42 | 103.32 | 185.7 | 556.381 | 187.855 | NO |
| Chosen: PX-629 (2.1 ppm in solids) | 0.237 | 0 | 0.0005 | 190.49 | 0.0026 | 0.0009 | yes |
| Returned Mk II films |   |   |   |   |   |   |   |
| Films | 40 |   |   |   |   |   |   |
| Area each, m2 | 0.1836 |   |   |   |   |   |   |
| Cadmium each, mg | 18.9712 |   |   |   |   |   |   |
| Cadmium in all, g | 0.7588 |   |   |   |   |   |   |
| Weight of all, kg | 4.0396 |   |   |   |   |   |   |
| Cd over the whole film, mg/kg | 187.855 |   |   |   |   |   |   |
| California total limit (TTLC), mg/kg | 100 |   |   |   |   |   |   |
| Most that could leach in a TCLP test, mg/L | 9.3927 |   |   |   |   |   |   |
| Federal leach limit (D006), mg/L | 1 |   |   |   |   |   |   |

**Sheet: Cost &amp; batch**

| Pilot run: web, batch and cost for 100 films |   |   |   |
|---|---|---|---|
| LA-40 price is my assumption. Everything else is from the library, the vendor sheets or the Cerritos sheet. |   |   |   |
| Films ordered | 100 |   |   |
| Films planned off the web (4 retains, the rest spare) | 106 |   |   |
| Good web, m | 33 |   |   |
| Start-up and shut-down, m | 12 |   |   |
| Total web, m | 45 |   |   |
| Coated area, m2 | 28.8 |   |   |
| Mix on the web, kg | 5.4861 |   |   |
| Pot and hose hold-up, kg | 0.8 |   |   |
| Mix needed, kg | 6.2861 |   |   |
| Mix to make, kg | 6.5 |   |   |
| Margin | 0.034 |   |   |
| Into the pot | grams | USD per g | USD |
| LA-40 monomer (price assumed) | 5247 | 0.025 | 131.175 |
| PX-629 paste | 161 | 15.562 | 2505.48 |
| LG-535 (already paid for) | 819 | 0.92 | 753.48 |
| N-644 | 273 | 3.6 | 982.8 |
| Barrier films, 660 mm web |   |   | 2286.9 |
| Material used |   |   | 6659.84 |
| Material per film |   |   | 66.5984 |
| Same, charging a whole 10 g dots purchase |   |   | 72.5435 |
| Coating charge |   |   | 2080 |
| Coating per film |   |   | 20.8 |
| Dots used, g dry solids (buy 10 g) |   |   | 8.0822 |

**Sheet: Film temp**

| Film temperature |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Aug 2026 runs. Rise over room; blank = air and engine, the rest scales with heat made in the film. |   |   |   |   |   |   |   |
| Run 1, clear blank |   |   |   |   |   | Room C | 24 |
| mm from bottom / left | 60 | 180 | 300 | 420 | 540 |   |   |
| 250 | 36.3 | 37.6 | 38.4 | 37.8 | 36.6 |   |   |
| 150 | 37.3 | 39 | 39.7 | 39.2 | 37.4 |   |   |
| 50 | 36.9 | 38.5 | 39.2 | 38.4 | 37.7 |   |   |
| Run 2, Mk II film T21-0043 |   |   |   |   |   | Room C | 24.2 |
| mm from bottom / left | 60 | 180 | 300 | 420 | 540 |   |   |
| 250 | 56.9 | 59 | 60.4 | 59.5 | 57.2 |   |   |
| 150 | 58.7 | 61.7 | 63.3 | 62 | 59.1 |   |   |
| 50 | 58.1 | 60.6 | 61.7 | 60.8 | 59.3 |   |   |
| Mean rise, blank, C | 14 |   |   |   |   |   |   |
| Mean rise, Mk II, C | 35.6867 |   |   |   |   |   |   |
| Center rise, Mk II, C | 39.1 |   |   |   |   |   |   |
| Hottest minus mean, Mk II, C | 3.4133 |   |   |   |   |   |   |
| Heat made in Mk II film at run conditions, W | 43.3781 |   |   |   |   |   |   |
| Rise per watt of film heat, C/W | 0.4999 |   |   |   |   |   |   |
| Rule: film mean = room + blank rise + (C/W x heat in this film). New film makes more heat than Mk II because nitride and InP dots waste more per photon, so it runs about 4 C hotter than the Mk II numbers. |   |   |   |   |   |   |   |

**Sheet: Ageing fit**

| Dot ageing |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PX-629 fitted on coupon temperature (drawer + 6 C at 1x, + 12 C at 2x), 168 h onward. The 95 C drawer is left out. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Parameter | M2-626 | LC-629 | PX-629 | PX-640C | Meaning |   |   |   |   |   |   |   |   |
| A, plateau after burn-in | 1.034 | 1.0281 | 1.0282 | 1.0202 | light out after the first week, day 0 = 1 |   |   |   |   |   |   |   |   |
| k at 73 C and 1x, per h | 0.0001 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |
| Ea, eV | 0.5226 | 0.5587 | 0.5583 | 0.4778 |   |   |   |   |   |   |   |   |   |
| n, blue flux exponent | 0.7981 | 0.9104 | 0.9699 | 0.8071 |   |   |   |   |   |   |   |   |   |
| Burn-in time constant, h | 40 |   |   |   |   |   |   |   |   |   |   |   |   |
| Reference temperature, C | 73 |   |   |   |   |   |   |   |   |   |   |   |   |
| Light out(t) = \[1 + (A-1)(1-exp(-t/tau))\] x exp(-k t),   k = k73 x exp(-Ea/kB x (1/T - 1/T73)) x flux^n. Fitted by least squares outside the sheet. To refit: Solver, minimise D16 by changing D5:D8. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sum of squares, PX-629 fit |   |   | 0.0004 | rms | 0.0025 |   |   |   |   |   |   |   |   |
| PX-629 coupon readings used |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   | coupon temperature, C | 51 | 66 | 72 | 81 | 101 |
| Coupon | Drawer C | Coupon C | Flux x | Hours | PL read | PL fit | Residual^2 | Loss rate per 1000 h from each drawer, 168 h on | 45 C 1x | 60 C 1x | 60 C 2x | 75 C 1x | 95 C 1x |
| PX629-45a | 45 | 51 | 1 | 168 | 1.0276 | 1.0269 | 0 | LG-535 | 0.0003 | 0.0005 | -0.0004 | 0.0005 | 0.0912 |
| PX629-45a | 45 | 51 | 1 | 336 | 1.0273 | 1.0256 | 0 | M2-626 | 0.0172 | 0.0373 | 0.0922 | 0.0813 | 0.2859 |
| PX629-45a | 45 | 51 | 1 | 504 | 1.0238 | 1.0243 | 0 | LC-629 | 0.0119 | 0.0252 | 0.0631 | 0.0533 | 0.2168 |
| PX629-45a | 45 | 51 | 1 | 672 | 1.0271 | 1.0231 | 0 | PX-629 | 0.0054 | 0.0194 | 0.0462 | 0.0412 | 0.2042 |
| PX629-45a | 45 | 51 | 1 | 840 | 1.0267 | 1.0218 | 0 | PX-640C | 0.0126 | 0.023 | 0.0538 | 0.0462 | 0.1946 |
| PX629-45a | 45 | 51 | 1 | 1008 | 1.0207 | 1.0205 | 0 | N-644 | 0.0016 | 0.0021 | 0.0029 | 0.0012 | 0.0939 |
| PX629-45a | 45 | 51 | 1 | 1176 | 1.0232 | 1.0193 | 0 | FR-631 | 0.0028 | 0.0044 | 0.0105 | 0.0089 | 0.115 |
| PX629-45a | 45 | 51 | 1 | 1344 | 1.021 | 1.018 | 0 |   |   |   |   |   |   |
| PX629-45a | 45 | 51 | 1 | 1512 | 1.0188 | 1.0168 | 0 | Read across: LG-535 and N-644 do not age in any drawer up to 81 C coupon temperature. At 95 C even they lose 9% per 1000 h, and Rosa found the color in the laminate. That is the barrier laminate browning, a different failure, so it must not set the slope for the dots. No sign of it at 81 C in 1512 … |   |   |   |   |   |
| PX629-45b | 45 | 51 | 1 | 168 | 1.0255 | 1.0269 | 0 |   |   |   |   |   |   |
| PX629-45b | 45 | 51 | 1 | 336 | 1.0238 | 1.0256 | 0 |   |   |   |   |   |   |
| PX629-45b | 45 | 51 | 1 | 504 | 1.0185 | 1.0243 | 0 |   |   |   |   |   |   |
| PX629-45b | 45 | 51 | 1 | 672 | 1.0234 | 1.0231 | 0 |   |   |   |   |   |   |
| PX629-45b | 45 | 51 | 1 | 840 | 1.0182 | 1.0218 | 0 |   |   |   |   |   |   |
| PX629-45b | 45 | 51 | 1 | 1008 | 1.0249 | 1.0205 | 0 |   |   |   |   |   |   |
| PX629-45b | 45 | 51 | 1 | 1176 | 1.0206 | 1.0193 | 0 |   |   |   |   |   |   |
| PX629-45b | 45 | 51 | 1 | 1344 | 1.0194 | 1.018 | 0 | Edge dead band, Rosa, PX-629 strips at 66 C coupon temperature |   |   |   |   |   |
| PX629-45b | 45 | 51 | 1 | 1512 | 1.0148 | 1.0168 | 0 | Hours | Band, mm | Fit, mm |   |   |   |
| PX629-60a | 60 | 66 | 1 | 168 | 1.0246 | 1.0251 | 0 | 0 | 0 | 0 |   |   |   |
| PX629-60a | 60 | 66 | 1 | 336 | 1.0236 | 1.022 | 0 | 250 | 0.6 | 0.6182 |   |   |   |
| PX629-60a | 60 | 66 | 1 | 504 | 1.0166 | 1.0189 | 0 | 500 | 0.9 | 0.8743 |   |   |   |
| PX629-60a | 60 | 66 | 1 | 672 | 1.0178 | 1.0159 | 0 | 750 | 1.1 | 1.0708 |   |   |   |
| PX629-60a | 60 | 66 | 1 | 840 | 1.0157 | 1.0129 | 0 | 1000 | 1.2 | 1.2365 |   |   |   |
| PX629-60a | 60 | 66 | 1 | 1008 | 1.0111 | 1.0098 | 0 | 1250 | 1.4 | 1.3824 |   |   |   |
| PX629-60a | 60 | 66 | 1 | 1176 | 1.0056 | 1.0068 | 0 | 1500 | 1.5 | 1.5143 |   |   |   |
| PX629-60a | 60 | 66 | 1 | 1344 | 1.0044 | 1.0038 | 0 |   |   |   |   |   |   |
| PX629-60a | 60 | 66 | 1 | 1512 | 0.9969 | 1.0008 | 0 | Band = c x sqrt(hours), c = | 0.0391 |   |   |   |   |
| PX629-60b | 60 | 66 | 1 | 168 | 1.0244 | 1.0251 | 0 |   |   |   |   |   |   |
| PX629-60b | 60 | 66 | 1 | 336 | 1.0208 | 1.022 | 0 |   |   |   |   |   |   |
| PX629-60b | 60 | 66 | 1 | 504 | 1.0196 | 1.0189 | 0 |   |   |   |   |   |   |
| PX629-60b | 60 | 66 | 1 | 672 | 1.0149 | 1.0159 | 0 |   |   |   |   |   |   |
| PX629-60b | 60 | 66 | 1 | 840 | 1.0111 | 1.0129 | 0 |   |   |   |   |   |   |
| PX629-60b | 60 | 66 | 1 | 1008 | 1.0079 | 1.0098 | 0 |   |   |   |   |   |   |
| PX629-60b | 60 | 66 | 1 | 1176 | 1.0055 | 1.0068 | 0 |   |   |   |   |   |   |
| PX629-60b | 60 | 66 | 1 | 1344 | 1.0008 | 1.0038 | 0 |   |   |   |   |   |   |
| PX629-60b | 60 | 66 | 1 | 1512 | 0.9986 | 1.0008 | 0 |   |   |   |   |   |   |
| PX629-60Ha | 60 | 72 | 2 | 168 | 1.0163 | 1.0198 | 0 |   |   |   |   |   |   |
| PX629-60Ha | 60 | 72 | 2 | 336 | 1.0129 | 1.0115 | 0 |   |   |   |   |   |   |
| PX629-60Ha | 60 | 72 | 2 | 504 | 0.9994 | 1.0032 | 0 |   |   |   |   |   |   |
| PX629-60Ha | 60 | 72 | 2 | 672 | 0.9942 | 0.995 | 0 |   |   |   |   |   |   |
| PX629-60Ha | 60 | 72 | 2 | 840 | 0.9867 | 0.9869 | 0 |   |   |   |   |   |   |
| PX629-60Ha | 60 | 72 | 2 | 1008 | 0.98 | 0.9789 | 0 |   |   |   |   |   |   |
| PX629-60Ha | 60 | 72 | 2 | 1176 | 0.9707 | 0.9709 | 0 |   |   |   |   |   |   |
| PX629-60Ha | 60 | 72 | 2 | 1344 | 0.9579 | 0.963 | 0 |   |   |   |   |   |   |
| PX629-60Ha | 60 | 72 | 2 | 1512 | 0.9578 | 0.9551 | 0 |   |   |   |   |   |   |
| PX629-60Hb | 60 | 72 | 2 | 168 | 1.0184 | 1.0198 | 0 |   |   |   |   |   |   |

… (26 more rows in the original file)

… (8 more sheets in the original file: Comp, SSI, Locus, Spectra, Absorption, CIE, Emitters, Coupons)
