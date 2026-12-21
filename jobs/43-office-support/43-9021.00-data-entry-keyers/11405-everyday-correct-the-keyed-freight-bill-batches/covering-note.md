Christina,

Batches 3607-3624 are done. The corrected file is ready to load, and the correction report has the three BE-14 tabs, with the operator code on every line.

| | |
|---|---|
| Bills in the corrected file | 449 (451 keyed, less 2 duplicates deleted) |
| Ready for Rating, STAT O | 440 |
| Held, STAT H | 9 |
| Corrections | 68 |
| Referred to you | 10: the 9 held bills plus 1 that was never keyed |
| Batches in balance | 16 of 18 |

I checked every bill against the tables and batch control. 36 of the 68 corrections were on bills the edit had passed at O. Those include five accounts that were valid but belonged to another customer, and three wrong classes.

**Still out of balance**
- **3608:** the lines are 200 lb over. On SEQ 21 I can't tell which of the three weights is wrong.
- **3615:** PRO 430562834 was never keyed. The batch is short 1 bill, 15 pieces and 2,802 lb.

**For Nadia on Tuesday:** the REFERRED tab says what to look for on each of the 10.

**Hazmat, please don't wait for Tuesday if you can help it:** BE-14 wants the hazmat desk to see these two, and the freight has already been picked up.
- **3616 SEQ 9:** flammable adhesive keyed HM N.
- **3623 SEQ 2:** cleaning compound keyed HM Y.

**Please know before you load**
- **SEQ gaps:** SEQ 6 is missing in 3612 and SEQ 1 in 3620. Those were the duplicates, and I did not renumber.
- **3622 SEQ 8:** I changed the consignee state from OH to MI. The ZIP is Troy, Michigan, and DEST was keyed DET. There is also a Troy, Ohio, so this is the one correction I'd glance at if you have the image.
- **Warnings:** I accepted four of the five because their batches balance with them. The fifth, a COD on 3611 SEQ 6, was a misplaced decimal: 27,798.90 is now 2,779.89.
- **Edit not rerun:** I repeated the BE-14 checks on the corrected file, but I can't run FB210 from here.

**For your talk with the temps:** I'm assuming T01 and T02 are theirs. Together they have 34 of the 78 lines on the report. Per 100 bills keyed, that is T02 24, AHU 19, AHA 17, T01 16 and CGA 12, so it isn't only the temps.

Files are in output/:
- FBKEY_3607-3624_COR.xlsx
- FBKEY_3607-3624_Corrections.xlsx
