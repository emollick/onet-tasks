I've finished the TLS-1 design proposal (nine pages) and the workbook. The proposal asks the board for **$815,000** to build one vented gauge sensor with a LIN output. $420,000 is released now. The other $395,000 waits for the hardware tests and for written commitments from Sandhill and Loadline.

| | Result | Limit |
|---|---|---|
| Unit cost | $10.94 | $11.04, where Cadereyta drops below the margin floor |
| Payback from start of production | 32.9 months | 36 months |
| Load error at 34,000 lb, trailer rolled | ±480 lb calculated | ±510 lb promised |

**The quarter percent: we say no.** Sandhill's pilot already used quarter-percent transducers. The errors came from two other things:
- **Outside air pressure:** the logger subtracted a fixed sea-level value, so trailers read about 1,680 lb light at Lerma.
- **Trailers that hadn't rolled:** the suspension holds back part of a load change until the trailer moves.

With the air pressure corrected, all 114 rolled weighings fall within 510 lb, leaving out two tickets with suspension faults. Section 5 is written for Nathan to send to Vernon, but only after the board approves. It also tells Vernon that no pressure sensor can meet R-09 before the trailer moves.

**Programs:** we take Sandhill, Loadline, Cadereyta and Coastal Bend. Kestrel's volumes are Sandhill's own trailers, so I left them out. Brazos Bend is the costly refusal, about $1.1 million on paper, because they want to invoice from the reading.

**Concept A** is binned. It is sealed and absolute, so it repeats the pilot's error.

**Where the case is thin**
- **Both big customers are needed.** Winning only one, even at full volume, takes payback to 38–39 months. So does Loadline selling only what retrofit plans usually deliver (37.6).
- **The accuracy margin is small.** If I don't subtract the pilot transducer's own error, the figure is ±508 lb.
- **Calibration runs out in FY31** on weighted volumes. The $640,000 second chamber is flagged but not requested.
- **Detecting that the trailer has rolled is untested.** The design depends on it.

**Before it goes to the board**
- Fill in "Prepared by" on page 1.
- Ask Bradley Rojas whether the March samples can use machined housings. I assumed they can.
- Check the test pass values in section 10. They are my proposals, except where ES-4471 sets them.
- If the board approves, the die order must go out in early October to make the March samples.

Files are in output/:
- TLS-1_design_proposal.docx
- TLS-1_workbook.xlsx
