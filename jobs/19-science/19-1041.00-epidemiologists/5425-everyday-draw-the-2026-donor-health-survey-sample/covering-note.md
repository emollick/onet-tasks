Beverly,

The Wave 4 sample is drawn. The release is **4,114 packets**, which is under the 4,400 print order. The mail file, the sample master and Appendix C are ready. I've added the short program that made the draw, so it can be rerun.

| Stratum | Frame | Mailed | Expected completes | Margin of error, points |
|---|---|---|---|---|
| 1 Apheresis | 312 | 312 (all) | 138 | **± 6.2** |
| 2 New donor | 2,290 | 1,241 | 240 | ± 6.0 |
| 3 Repeat female, lower | 2,514 | 725 | 242 | ± 6.0 |
| 4 Repeat female, higher | 722 | 447 | 195 | ± 6.0 |
| 5 Repeat male, lower | 2,211 | 832 | 239 | ± 6.0 |
| 6 Repeat male, higher | 1,426 | 557 | 225 | ± 6.0 |
| **Total** | **9,475** | **4,114** | **1,280** | **± 2.9** |

**For Omar**
- **Apheresis won't make the 6 points.** It needs 145 completes, which at the Wave 3 yield means mailing 328, and there are only 312 donors. We are mailing all of them, as the protocol provides. This is in the notes section.
- **The other five strata have no slack.** They make 6.0 only if yields hold. Wave 3 brought in 1,213 usable questionnaires against 1,288 expected, because yields fell in every stratum. Another drop like that would put all six strata over 6 points.

**Before you upload**
- **Please ask Jordan one question.** Could a later deferral hide an infectious marker deferral? The extract shows only each donor's most recent deferral. I removed everyone with a marker code showing, but 296 sampled donors carry some other deferral code. If he finds any hidden ones, hold the file and tell me.
- **File name:** it carries the 21st, as you asked. Maria's spec wants the date it is sent, so rename it if the upload slips. It should go through her transfer site, not email.

**Counts to check against Maria's confirmation**

| | English | Spanish | Total |
|---|---|---|---|
| Drop 1 | 2,017 | 42 | 2,059 |
| Drop 2 | 2,012 | 43 | 2,055 |

**Appendix C:** I dated the draw and my sign-off 21 May; correct that if you need a different date. Omar's and Charlotte's lines and the filing date in the footer are blank. The seed is 20260430, and the software versions are in C.3.

**For the analysis, not the mailing:** 1,009 of the 4,114 were also in the Wave 3 sample, including 228 of the 312 apheresis donors. The protocol treats overlap between waves as negligible, so we should revisit that before testing change from Wave 3.

Wei

Files are in output/:
- RBCBC_DHSS_W4_MAIL_20260521.csv
- DHSS_W4_sample_master.xlsx
- DHSS_W4_AppendixC_Sample_Selection_Record.docx
- DHSS_W4_draw.py
