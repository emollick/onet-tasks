Dear Ngozi,

The upgrade plan (7 pages), the cutover runbook and 39 numbered scripts are ready. Nothing has been run on any server. The scripts have had only a basic text check, so rehearsal 3 will be their first real test.

**Move on 20 and 21 June, not over Memorial Day**
- **Freeze:** 23 to 26 May is the advance payment freeze. It covers ProducerPay and the systems it reads.
- **Time:** Mr. Freeman allows three hours on paper until the end of May. All four databases in one outage need 6 h 11 min under DBS-07, which is also more than his June limit of 4 h 30 min.
- **What fits:** MilkTrack, LotTrace and ProducerPay move together on Sunday 21 June from 00:00, with release planned for 03:09. With contingency and a full rollback it ends at 04:18, 12 minutes inside the limit.
- **FrioDW:** It is copied on Saturday without an outage. The dispatch plan is written before midnight.
- **Reserve date:** 18 and 19 July also fits, but falls five days after Microsoft's support ends.

**Please do not confirm 36 percent**
- **What you can say:** about 10 percent less query time for the three operational databases on the first morning, and about 28 percent from late August. Rehearsal 3 must confirm both.
- **Why not 36:** the rehearsal ran on Developer Edition, which has features our Standard Edition lacks. Mr. Guzman's setting also made four scale house statements 61 to 286 percent slower. It paid only 1,229 of 3,697 settlement lines, without any error.
- **Warehouse:** it will probably become slower. I estimate the nightly load at about 5 h 20 min instead of 2 h 08 min.

**Decisions needed**
1. **Second administrator (you, by 2 April).** DBS-07 requires two on the night, and Mr. Luna has approved leave from 19 to 28 June. I have named Mr. Guzman, who would need the rights. Mr. Luna's part is the preparation and the follow-up.
2. **Exception to DBS-07 (Ms. Stone, in writing, by 2 April).** After release there is no way back to SQL Server 2016 without losing what was entered since. Reversing log shipping, as Mr. Guzman suggests, cannot work. The request is in section 7 of the plan.
3. **Edition (the Committee, by 15 May).** Please ask Canyon Rim now for an Enterprise quotation, and decide once rehearsal 3 has measured the warehouse.

**Two conditions could still change the plan**
- **Database check:** it may take longer on Standard Edition than the 69 minutes we measured. The steps inside the outage may take 200 minutes at most.
- **Amarillo copy:** the hand-over to the new server has not been rehearsed.

I took the Standard Edition limits and the support end date from memory. Please have them checked against Microsoft's current pages before approval. The other assumptions are in section 10, including that you can be reached by telephone on the night. The Change Office still has to enter the telephone numbers in the runbook.

Files are in /work/output:
- CR-2026-0117_Upgrade_plan.docx
- CR-2026-0117_Cutover_runbook.xlsx
- scripts/ (01 to 49, with gaps between the phases)
