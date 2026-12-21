Regina,

The PMR form is filled in and ready for you to check Wednesday night. It's a Word file, five pages. **The main problem is that nothing we sell today meets all four of your must-haves, so November 9 isn't safe yet.** I'd hold the order until Peter's group gives us dates.

**Your four must-haves**
- **Legal in the room:** our hazardous-location version (-H) covers it.
- **PLC without the gateway:** our EtherNet/IP card isn't approved for use in the -H unit. It's also missing three of Dylan's tags: last bag weight, bag count and recipe select.
- **Weights:** the scale reads right, but bags get heavier as the surge bin fills. Of 1,044 bags counted, 187 were outside your limits, all heavy, and 182 of those were filled with the bin above 60%. No single preact setting fixes that.

| Pack | Bags outside limits (you allow 1%) | Average over label | Your limit |
|---|---|---|---|
| 25 lb | 11.4% | 0.097 lb | 0.06 lb |
| 50 lb | 20.7% | 0.172 lb | 0.10 lb |
| 25 kg | 20.2% | 0.166 lb | 0.10 lb |

- **January:** the unit is rated to 14 F, and your room hit 4 F last January.

**No engineering needed**
- **Sewing head:** our RD-23 remote display can be read from there.
- **Settler, conveyor permissive, horn and E-stop status:** our I/O expansion option (-R) handles these.
- **Shift total:** it's already in the unit. Press PRT, then 1.
- **Slow cycle:** this looks like a setup change. The settle delay was still at the factory 2.0 seconds, and about 0.6 should meet your cycle times. We need to check that weights hold at that setting.

Glove-friendly keys, product names, 25 recipes and kg by recipe are in as wants.

**Please check**
1. If the EtherNet/IP unit isn't ready by November 9, would you start on the gateway for a while or hold the install?
2. Can the leg be set to stop filling the bin at 60%? By the log, that plus a small preact change would meet your weight limits in the meantime.
3. I marked cycle time and the extra I/O as wants, since they weren't in your four. Is that right? I also read your cycle limit as an average, not every bag.
4. Test figures marked † are my proposals, such as 0 F for the cold test and 100 ms for PLC updates. Are you and Dylan all right with them?

Section 7 also has a few questions for Dylan. I dated the form August 17.

The file is `output/PMR_Steptoe_Ridge_LC-420.docx`.
