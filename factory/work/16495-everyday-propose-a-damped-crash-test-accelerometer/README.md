# Propose a damped crash-test accelerometer design: what the team of AIs handed in

[The task itself, and the first try](../../../jobs/17-engineering/17-2199.06-microsystems-engineers/16495-everyday-propose-a-damped-crash-test-accelerometer/) · [the team of AIs](../../README.md) · [all the folders](../README.md)

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work, revised it and graded it, and no person has checked it.

This is the work as it stood after the first round of reviewers. The first try, the request and the files that came with it are on [the page of the task](../../../jobs/17-engineering/17-2199.06-microsystems-engineers/16495-everyday-propose-a-damped-crash-test-accelerometer/). What the reviewers asked for, and what the AI said it did about each point, are in [the tables](../../../data/factory_points.csv).

## The files

Files ([all of them as text](handed-in-as-text.md)):

- [SII-P-2658\_Ostrander\_damped\_2000g\_proposal.docx](output/SII-P-2658_Ostrander_damped_2000g_proposal.docx) · Word document, 684 KB
- [SII-P-2658\_sizing\_workbook\_INTERNAL.xlsx](output/SII-P-2658_sizing_workbook_INTERNAL.xlsx) · Excel workbook, 153 KB

## The covering note the AI wrote with it

Wayne, the proposal (8 pages, on F-031) and the sizing workbook are ready. On hand calculation the design meets every must with every tolerance at its limit, provided Ostrander accepts our way of fitting damping (item 1).

**Design:** 25 µm device layer, four 370 × 80 µm beams, a 1035 µm square mass, 5.0 µm gaps top and bottom, and implant B. The die is 2.48 × 2.14 mm and goes in HS-64.

| | Ostrander asked for | Nominal | Worst case |
|---|---|---|---|
| Sensitivity at 23 °C, mV/V/g | 0.015 (target 0.020) | 0.0217 | 0.0201 |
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

**Ashley's labs:** the part suits 14 of the 16, or 2,087 units a year on top of Ostrander's 1,500. Two of those labs (115 units) would take any damping. The count uses output at 23 °C, where the 5 V labs only just clear: 0.1005 mV/g worst case against the 0.1 they need. At 50 °C that falls to about 0.097. Eight of the 14 labs (1,645 units) would then be slightly under what they asked for, so ask them whether their number is at room temperature.

**Please check before it goes out:**
1. **Damping fit.** Ostrander's spec reads as if natural frequency is left free in the fit. We hold it. Left free, our most damped units read up to about 1.1 and miss the 0.8 must.
   - The only alternative offered is a 5.5 µm bottom gap, and it is not a safe one. On the simple model it misses line 3, a must, at +5.5% (+3.3% with gas-film stiffness).
   - A free fit could still read about 0.85. Worst stress on the sensitive axis goes from 436 to 478 MPa, and the damping target is lost.
   - The proposal says all this and calls it a candidate to prove on lot 1.
2. **Natural frequency for their fit.** They can't measure it on a sealed part. I promised that we will measure it on uncapped dies from every wafer and print it on each certificate. Please confirm we can do that; it isn't in Vikram's sheet.
3. **Zero shift, 0 to 50 °C.** Three sigma on the SI-64U data is about 3 mV against a ±3 mV must, so I promised a check on every unit. The $400 has no time for it. If it takes 5 minutes a unit (my guess), either the price goes to $410 or we hold $400 and margin drops from 48% to 47%. Your call.
4. **Damping checks in production.** There is no time in the sheet for a frequency sweep on each unit either, so I offered samples from every wafer. Adding a 5-minute sweep to the zero-shift check would make the price $420, right at their target.
5. **Side-shock stress.** This is the thinnest stress margin, so it should be the first FEA job.
6. **Other commitments.** I put the 12 prototypes inside the NRE, and promised that part of lot 1 will be built at the 5.5 µm gap.
7. **Catalog rights.** The proposal says nothing about exclusivity. If Ostrander pays the NRE and Ashley wants a catalog part, settle that before the order.

The proposal is dated 18 December, so the 60-day price covers a 1 February order. The workbook has our costs, yields and the lab survey in it, so please keep it in-house.

Files are in output/:
- SII-P-2658_Ostrander_damped_2000g_proposal.docx
- SII-P-2658_sizing_workbook_INTERNAL.xlsx
