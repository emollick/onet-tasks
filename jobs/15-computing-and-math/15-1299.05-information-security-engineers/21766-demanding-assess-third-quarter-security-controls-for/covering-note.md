Dear Debra,

The memorandum (three pages) and the workbook are ready for your review.

**Two matters should not wait for the Committee.** The records stop at October 1, so I cannot tell whether either has been put right. Please have both checked now:
- **The composition and job-tracking database (WHRSQL01) has had no usable backup since September 1.** All 29 backups from September 2 left the database out but were logged as "success with warnings". There is no other copy. This is the matter the memorandum puts first.
- **White Horse Road sign-in and access records stopped reaching our monitoring on August 19.** Six simulated attacks there in September raised no alert.

**What the memorandum says**
- **Ratings:** five of the six controls are not effective. Awareness is partly effective.
- **Indicators:** three are Green, two Amber and four Red. The dashboard showed eight Green and one Red.

| Indicator | Dashboard | Ours |
|---|---|---|
| KPI-01 Endpoint agent coverage | 99.3% Green | 88.1% Red |
| KPI-02 Scan coverage | 100% Green | 88.6% Red |
| KPI-03 Remediation within time limit | 97.6% Green | 72.2% Red |
| KPI-04 Time to acknowledge | 65 min Green | 110 min Amber |
| KPI-05 Log source health | 100% Green | 100% Green |
| KPI-06 Phishing click rate | 14.2% Red | 8.6% Amber |
| KPI-07 Leaver access removal | 97.7% Green | 66.3% Red |
| KPI-08 Backup job completion | 99.6% Green | 98.6% Green |
| KPI-09 Restore test success | 100% Green | 100% Green |

- **Mr. George's question:** no, the records do not show that the program has gone backwards. A mail filter on trial was counted as staff clicking, and the August and September messages were harder.

**Judgments to settle before you sign**
1. **Are the 39 production-floor computers in scope?** I counted them, because the Catalogue covers any Company workstation running Windows. Seventeen are not in the asset register, so I assumed we own them. Without the 39, KPI-01 would be Amber and KPI-02 Green.
2. **Is endpoint protection "not effective" or "partly effective"?** This is the closest call. I chose the lower rating because the gap covers the whole production floor.
3. **Are you content with KPI-03 as a range?** The figure lies between 72% and 85%, depending on 156 fixes we cannot confirm. It is not Green on any reading.

The restore time of 26 to 34 hours is an estimate from much smaller tests. The memorandum also discloses that I am one of the analysts timed in KPI-04.

The memorandum contradicts several dashboard comments, so you may wish to speak to F. Long before it circulates. It contains no remedial proposals. I dated it November 13.

Files are in output/:
- Q3_2026_Control_Assessment_Memo.docx
- Q3_2026_Control_Assessment_Workbook.xlsx
