Heather,

The slide deck (16 slides with speaker notes, timed to 45 minutes) and the loss budget workbook are ready. All four links you want to move can run at 32 GT/s, but the board needs four changes.

Margins are in dB after the reserve, with the board at 85 C. ML-9 is your current laminate and VL-4 is the alternate.

| Channel | Today at 16 GT/s (ML-9) | Rate wanted | ML-9 | VL-4 | What it needs |
|---|---|---|---|---|---|
| A, digitizer card | +3.5 | 32 | −1.7 | +2.5 | Backdrill, VL-4, new clock buffer |
| B, SSD 1 | +10.8 | 32 | +6.6 | +8.4 | New clock buffer only |
| C, record buffer SSD | +4.3 | 32 | −4.1 | +2.3 | VL-4, new clock buffer |
| D, drive bay | +2.5 | 32 | −7.1 | −2.0 | Retimer, backdrill, new clock buffer |
| E, 10GbE controller | no change | 16 | +8.6 | +11.2 | Nothing |
| F, GNSS card | no change | 8 | +6.1 | +8.3 | Nothing |

- **Clock buffer:** U15 fails at 32 GT/s, with 0.163 ps of jitter against a 0.15 ps limit. All six of its outputs are in use, and the retimer needs a seventh.
- **Routing rules:** of the 16 in TG-DR-014, 12 change and 4 stay. Rule 3 (10.5 in with no calculation) is also too generous at 16 GT/s for the slot and the bay cable. None of your current routes is affected.
- **GE-C9 in a rev C board:** set channels A to D to 16 GT/s in Setup first. The ports will otherwise try for 32.

**Decisions for your side**
1. Will you pay for VL-4? With backdrill it comes to about 1.44 times today's panel price and 22 working days. I recommend it, mainly for the record buffer. ML-9 with backdrill is 1.04 times and 17 days, but C stays at 16 GT/s and A's longest pair must come down to 5.2 in.
2. Can Terrence confirm that the digitizer card and drives run at 32 GT/s, and what recording rate he needs? If about 7 GB/s is enough for the record buffer, the case for VL-4 is much weaker.

**Please check or keep in mind**
- The "today" figures use the GE-C9 module allowances, because TN-118 has none for GE-C7.
- The VL-4 loss figures are the board shop's. Laura should measure a coupon from the first lot.
- The clock limits at 8 and 32 GT/s, and the 4.0/5.0/6.0 comparison, are from my knowledge of the PCIe specification, not your files.
- Rule values marked "Practice" (spacing, ground vias, glass, breakout) are starting points. Juan should confirm them in a field solver.
- The error-count and cold-start pass limits in Anna's procedure are my proposals.

For Juan: the "Try it" sheet opens on the recommended build. He can type over any yellow cell to see the new margin.

Files are in output/:
- TG-4200_PCIe5_session.pptx
- TG-4200_PCIe5_loss_budget.xlsx
