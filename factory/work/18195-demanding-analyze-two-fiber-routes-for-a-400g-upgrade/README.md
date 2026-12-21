# Analyze two fiber routes for a 400G upgrade: what the team of AIs handed in

[The task itself, and the first try](../../../jobs/17-engineering/17-2199.07-photonics-engineers/18195-demanding-analyze-two-fiber-routes-for-a-400g-upgrade/) · [the team of AIs](../../README.md) · [all the folders](../README.md)

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work, revised it and graded it, and no person has checked it.

This is the work as it stood after the second round of reviewers. The first try, the request and the files that came with it are on [the page of the task](../../../jobs/17-engineering/17-2199.07-photonics-engineers/18195-demanding-analyze-two-fiber-routes-for-a-400g-upgrade/). What the reviewers asked for, and what the AI said it did about each point, are in [the tables](../../../data/factory_points.csv).

## The files

Files ([all of them as text](handed-in-as-text.md)):

- [CCI-26\_link\_analysis.xlsx](output/CCI-26_link_analysis.xlsx) · Excel workbook, 295 KB
- [CCI-26\_memo\_Patterson.docx](output/CCI-26_memo_Patterson.docx) · Word document, 158 KB

## The covering note the AI wrote with it

Cheryl,

I've built the link analysis workbook, with the settings sheet as its own tab, and a three-page memo to Harold. **Please don't sign Corvant's settings.** South can carry the full 1.6T on November 2 if one repair holds. North can carry Tier 1 (800G) that day and the rest by December 18. Until then Tier 2 runs on South alone, so a South outage takes it down.

| Route | Run | Margin, Rouge to Hagar | Margin, Hagar to Rouge |
|---|---|---|---|
| South | 4 x 400G | 2.5 dB | 2.5 dB (1.0 dB until repaired) |
| North | 8 x 200G | 5.7 dB | 5.7 dB |

The requirement is 2.0 dB. North at 300G ends at 1.4 dB.

- **Why North is lower:** N3, N4 and N5 are low-dispersion fiber, not the G.652.D in our plant record. Corvant relied on that record.
- **Launch:** +1.8 dBm everywhere except +0.2 dBm into N3 to N5. Corvant's +4.0 dBm would exceed the amplifiers' total output limit.
- **Homer's openings:**
  1. S2, 37.4 km from Sharon, fiber 2, week of September 14. South can't run 400G without this one, and Corvant didn't list it.
  2. S3, 52.8 km from Convis, fiber 1, same week.
  3. N2, 61.9 km from Hadley, fiber 2, week of October 12.
- **Duane's hits:** They are lightning, and more power won't help. Of the 39 unexplained drops, 38 match a direct strike within a second. The fix I expect to work is the module's Fast tracking setting. It costs 1.0 dB, already in the margins, but I've seen no test of it against a strike.

**If the S2 repair fails its test on September 18**
- Homer's October opening goes back to S2. Folake orders four more modules that day ($45,600), unless we ordered 12 in July.
- If the bend is still there on October 16, South runs 4 x 300G (1.2T, 4.3 dB) on the same modules, with the Sharon amplifier toward Rouge at +1.7 dBm to stay inside its gain limit. The other 400G of Tier 2 has no route until North's last four waves are up, then North only.
- The four modules would be ready about December 25, so South could stay at 1.2T past December 18. That leaves one week before Aisha's 60 days run out on January 1. It is tight, and she can't extend it.

**Dates that matter**
- **Thursday, July 23:** Ask Harold to approve up to $136,800. That covers the eight modules North needs ($91,200) and four more if South needs them.
- **Thursday, July 23:** Eric rules on whether a repaired splice can be credited against the 24-month loss rule. The requirement doesn't cover it. If he refuses, South needs 6 x 300G and starts November 2 at 1.2T, and I'd need to reissue the settings sheet.
- **Friday, July 24:** Folake places the order whether or not Eric has ruled: eight if he accepts, 12 if he refuses or hasn't answered. The modules would be ready October 30, too tight to promise for November 2.
- **Friday, July 31:** Aisha papers the Tier 2 exception. Ask for the full 60 days, to January 1, because she can only do it once. December 18 stays our target. Tell her about the 1.2T case too.
- **Monday, August 31:** Duane needs approved work windows for all three openings, with the EMS and Protection owners. The fibers are live, and opening 2 cuts all South traffic toward Hagar. The same approval and tenant notice cover the North launch change, which touches EMS, relay and 62 tenant waves.

**What the North launch change does to live waves:** The OSNR reading falls about 0.8 dB on end-to-end waves and 1.4 dB on OT-N-08. Calculated signal quality improves by about 0.5 dB. OT-N-07 has about 5.7 dB of Q margin, but the other waves' margins weren't in the folder, so Duane and the tenants should check theirs first. If the change isn't approved by October 16, North starts at today's +1.8 dBm with 5.3 dB, so November 2 doesn't depend on it.

**Check before you sign**
1. North's figures are calculated, because no CX-4 has been tried there. 200G holds if the wave-to-wave interference is 2 dB worse than I calculated. On South, the same error uses up all the spare margin.
2. The August 31 date is my assumption. The folder has no approval times for EMS or relay circuits and no notice terms for the North leases.
3. The memo asks Betty to confirm Fast tracking in writing by August 14, after you sign. It is the better setting either way.
4. An order of eight includes no spares. Two would add $22,800.

The memo goes out under your name. It leaves out Aisha's contract terms because Betty will see it, and it says the settings sheet is sent separately. **Send Corvant the Settings tab as a PDF, not the workbook or a copied tab.** It prints on two pages. The other tabs hold contract terms, customer names and internal notes, and a copied tab keeps links to them. The signature block is blank, and the wave names are placeholders for Duane to rename.

Files are in output/:
- CCI-26_link_analysis.xlsx
- CCI-26_memo_Patterson.docx
