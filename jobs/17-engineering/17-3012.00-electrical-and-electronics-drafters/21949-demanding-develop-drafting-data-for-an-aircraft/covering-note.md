Doug,

DDS-7401 is filled in for the whole harness, and the two-page memo goes with it. Two items are on HOLD because they need changes outside drafting. The sheet is run on the values I recommend.

**To decide**
1. **HOLD 1, light breakers C7402 and C7403 (you, by Fri 23 Jan).** Change both from 10 A to 7.5 A. The cargo light connector takes 20 AWG at most, and 20 AWG is not protected at 10 A. Thomas should not cut wires 115 to 126 or 135 to 146 until this clears.
2. **HOLD 2, valves on PO 48817.** Change L2 to SV-216-A and L3 to SV-216-B, at the same price and lead time. As drafted, the three plugs on the manifold can be swapped. I need your approval by Fri 23 Jan, and Dmitri has to amend the PO before it goes out on the 30th.
3. **Spares (Dmitri, by Fri 23 Jan).** The customer gets eight, not 14. Eight fills CND-12 to 79.9 percent against the 80 percent limit, so the conduit stays as it is. Nothing can be added through it later.

**Gauges**
- All your power feeder and lighting gauges went up, and the horn wire needs a short 20 AWG adapter at P7401. The rest are confirmed at 22 AWG.
- Wire 151 to the DCU goes to 18 AWG because of the solenoids. At 20 AWG the worst valve drops 2.26 V against a 2.0 V limit. At 18 AWG it drops 1.84 V.

**Hinge loop:** 23.1 ± 0.25 in., the tolerance Thomas said he can hold.

**Please check**
- **Wire 202:** it is drawn with RX A on DCU pin 11 and RX B on pin 10, the reverse of the TX pair order. I kept it as drawn. Confirm it with the Corvane pinout before crimping.
- **Splice locations:** the schematic does not locate SP1 or SP30. I put SP1 at the flood branch tee and SP30 12 in. from the DCU connector.
- **Part numbers and limits:** the connector specs and AC 43.13-1B were not in the package. I worked the contact, plug and seal data and the breaker and voltage drop limits from my own knowledge of them. Check the part numbers against stock before the kit is pulled.
- **Horn wire at P7401-E:** it is too thin for the connector seal and needs a sleeve, which is not in the kit totals.

Kit quantities have no shop attrition added. I left "Prepared by" and the dates blank for you. SCH-7401 and ICD-7401 both need revisions to match; the memo lists what changes.

Files are in /work/output:
- DDS-7401.xlsx
- DDS-7401_memo.docx
