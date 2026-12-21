Wayne, the proposal (7 pages, on F-031) and the sizing workbook are ready. On hand calculation the design meets every must with every tolerance at its limit. Lines 5 and 6 (damping) depend on a fit method that Ostrander still has to accept.

**Design:** 25 µm device layer, four 370 × 80 µm beams, a 1035 µm square mass, 5.0 µm gaps top and bottom, and implant B. The die is 2.48 × 2.14 mm and goes in HS-64.

| | Ostrander asked for | Nominal | Worst case |
|---|---|---|---|
| Sensitivity, mV/V/g | 0.015 (target 0.020) | 0.0217 | 0.0201 |
| Natural frequency, kHz | 18 min | 19.2 | 18.2 |
| Damping ratio, 0 to 50 °C | 0.3 to 0.8 | 0.49 to 0.55 | 0.40 to 0.69 |
| Peak stress at 10,000 g, MPa | our limit, 500 | 425 | 465 |
| Price at 1,500 a year | $420 target | $400 | |
| NRE | $200,000 budget | $181,000 | |
| 12 prototypes | 30 Sep 2027 | 23 Aug 2027 | |
| Production release | 31 Mar 2028 | 10 Jan 2028 | |

**Misses:**
- **Tempco:** it runs −0.13 %/°C against a ±0.10 target. The on-die fix costs 30% of the output, which would break the sensitivity must.
- **Transverse:** the 2% target is met on most units, not all.

**Susan's question:** no, we can't just close the gaps on the SI-64U. No gap gives both the right damping and safe stress at 10,000 g. The proposal shows the table.

**Ashley's labs:** the part suits 14 of the 16, or 2,087 units a year on top of Ostrander's 1,500. Two of those (115 units) would take any damping. The 5 V labs only just clear, at 0.1005 mV/g worst case against the 0.1 they need.

**Please check before it goes out:**
1. **Damping fit.** Ostrander's spec doesn't say whether natural frequency is held during the fit. We hold it. If they leave it free, our most damped units read above 0.8 and miss the must. The proposal asks them to accept our method and offers a 5.5 µm bottom gap as the fallback.
2. **Side-shock stress.** This is the thinnest stress margin, so it should be the first FEA job.
3. **Damping checks in production.** Vikram's sheet has no time for a frequency sweep on each unit, so I offered samples from every wafer. My guess of 5 minutes a unit for a full sweep would make the price $410.
4. **My commitments.** I put the 12 prototypes inside the NRE, and promised that part of lot 1 will be built at the 5.5 µm gap.
5. **Catalog rights.** The proposal says nothing about exclusivity. If Ostrander pays the NRE and Ashley wants a catalog part, settle that before the order.

The proposal is dated 18 December, so the 60-day price covers a 1 February order. The workbook has our costs, yields and the lab names in it, so please keep it in-house.

Files are in output/:
- SII-P-2658_Ostrander_damped_2000g_proposal.docx
- SII-P-2658_sizing_workbook_INTERNAL.xlsx
