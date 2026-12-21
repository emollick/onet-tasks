Priya, the technical design v1.0, the March control figures and the cover note are ready. The cover note goes out under your name, so please read it before you send it.

**What changed in the design**
- v0.7 would have given wrong figures. Its data was weekly, it ended rent at check-in, it dropped sold machines, and it counted the rent twice when a machine was swapped. It also let every branch manager see every branch.
- All of that is corrected, and Appendix C gives each change and the reason.
- The February argument is settled by keeping two answers for a closed month. The closed figure is frozen, and bonuses are paid on it. The corrected history sits beside it.
- The report should be ready at 5:37 am. That relies on step times from Jacob's v0.7 test, so he needs to time it again in the first week.

**March figures**
- Rent agrees with Sara's ledger to within a cent on every account, in every branch: $3,548,992 in total.
- Company time utilization is **50.8%**, against 56.4% on the Excel scorecard. Most of the drop comes from stopping rent at the call-off, as the signed requirements say.

**What needs your attention**
1. **The bonus gate.** On the Excel scorecard all seven branches met 48% in March. On the new measure four would. This is Vincent's decision, before the April letters go out. The design keeps 48% until he says otherwise.
2. **The April close.** Please ask Tunde now for an extract on the evening Sara closes April, probably around 8 May. If the build runs late, that close can't be rebuilt without it.
3. **Other answers needed.**
   - **Joyce:** the managers' names and sign-ins.
   - **Vincent:** the January and February letter figures, and whether March was paid on the Excel scorecard. I assumed it was.
   - **Sara:** her April close date, and whether she wants ledger figures shown for older months.

**What has not been tested**
- I ran the main load queries on both extracts in a test database, and they reproduce the control figures.
- Nothing has been run on Azure SQL. The month-end lock, the nightly run procedure and the Power BI measures have not been run at all.
- Jacob should expect to fix some syntax, but the rules should stay as written.
- He should test March against the two extracts, not the live replica, because March keeps being corrected there.

Files are in output/:
- FUS_Technical_Design_v1.0.docx
- FUS_Control_Figures_2026-03.xlsx
- FUS_Cover_Note_Joyce_Sara.docx
