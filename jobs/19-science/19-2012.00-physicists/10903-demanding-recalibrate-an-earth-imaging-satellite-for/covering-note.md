Donna, the calibration file, reissue list, memo and calculation are done. v2.0 passes every ICD rule, and I recomputed the reissue list with separate code and got the same answers.

**Changes since launch**

| Band | Change to now | Cause |
|---|---|---|
| Blue | −3.5% | Contamination film. Blue was down 5.4% before the April bake-out, which mostly cleared it; it is now building again more slowly. |
| Green | −1.9% | Same film |
| Red | −0.4% | Same film, weak |
| Red edge | +0.8% | Detector run 12 °C warmer since 23 April |
| Near infrared | +2.1% | Same warming |

The warmer detector also tripled the dark signal, which v1.2 does not account for.

**Orders:** 123 of 194 need reissuing.
- 77 are for lost blue response.
- 46 are mainly for the dark signal after 23 April. In seven of these, near infrared over reservoirs drops 15% to 19%. All seven belong to James River WDD, so I suggest calling them before Glenda's notice goes out.

**Adam's claim:** no, we can't stand behind 2%. The number we can print is **7% (95% confidence)**, and only for products made with v2.0. It rests on Landsat 9 and Sentinel-2B each being good to about 3% (one sigma). I took that figure from general knowledge because it isn't in the folder, so please have someone confirm it before printing.

**To act on:**
- **Flight Operations:** the file only holds while the detector stays at −8 °C. A processor reset on 9 July put it back to −20 °C for eight days, and the log said imaging was not affected. The memo asks Tuan to make the −8 °C table the one that loads after a reset.
- **Recent orders:** the archive list stops at 7 September. Anything shipped on v1.2 since then needs the same test.
- **Fourth quarter:** these values are a forecast from matchups ending 8 September. I recommend checking them against new matchups in mid-November.

I dated the file 25 September and put "Image Quality, work order IQ-2291" in its author field; change either if you prefer. My other calls are at the end of the memo.

Files are in output/:
- sr2_cpf_v2.0.json
- reissue_list.csv
- SR2_CPF_v2.0_memo.docx
- calculation/ (start with README.txt, which has Luz's steps for next quarter)
