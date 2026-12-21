Rebecca,

The RF model workbook is done. All six read points have an antenna and cable combination that passes ENG-014, and the order comes to **$3,764.80**: $2,488.00 for 18 antennas and $1,276.80 for 18 cable assemblies.

| Read point | Pick (lowest cost that passes) | Mode | Cost | Closest to a limit |
|---|---|---|---|---|
| RP-1 Door 1 | PA-9 / LMR-240 | 2 | $752.75 | Read time 1.59×, needs 1.50× |
| RP-2 Door 2 | PC-6 / LMR-400 | 3 | $664.75 | Reader supply 1.25 dB under max |
| RP-3 Door 3 | PA-9 / LMR-400 | 2 | $1,124.20 | Read time 1.59×; reader supply 1.00 dB under max |
| RP-4 Wash line | PN-12 / LMR-240 | 4 | $636.75 | FCC EIRP 2.93 dB under, needs 0.50 |
| RP-5 Wrapper | PA-9 / LMR-240 | 4 | $347.05 | Stray tag in Lane B 3.60 dB, needs 3.00 |
| RP-6 Cage door | PC-6 / LMR-240 | 4 | $239.30 | Reader supply 0.50 dB under max |

The weakest tag at every read point sits at 6.1 to 6.2 dB on the forward link, against a minimum of 6. That is by design, because ENG-014 sets the lowest power that works.

**For Thursday**
- **Doors 1 and 3 have little room on speed or tag count.** They pass up to 280 ft/min (3.2 mph) or 107 tags. The posted limit is 3 mph and loads carry 98 tags. Past either figure, no combination on the parts list passes at those two doors.
- **Door 2 does not match its neighbors.** The cheaper PC-6 passes there, but at Doors 1 and 3 it fails on the staged loads in Lanes A and C. PA-9 / LMR-240 also passes at Door 2, for $88.00 more, if you want it to match Door 1.
- **What to change:** the yellow cells on the Summary sheet. If a pick fails, Ethan's sheet shows HOLD in place of that reader's settings, and Selam's order list carries a HOLD warning.

**For Selam on Friday**
- RP-2 and RP-6 cables need RP-TNC at the antenna end; the rest need N. I assumed both cost the same.
- Cables ordered Friday should arrive February 25 or 26. The parts list gives no lead time for antennas, so she needs to confirm that before the March 2 install.
- Mounting hardware is not on the parts list, so it is not in the order.

**Please confirm:** ENG-014 does not state the FCC limits themselves. I used 30 dBm conducted and 36 dBm EIRP, the standard limits for a reader hopping on at least 50 channels.

I tested the workbook in LibreOffice with 11 sets of changed inputs, and it matched a separate calculation each time. I have not opened it in Excel itself. It needs Excel 2019 or later.

The workbook is `output/36th_St_RF_model.xlsx`.
