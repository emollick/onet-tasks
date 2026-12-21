Tamika,

The network analysis for Action 3 is ready for Denise: the Excel workbook, the one-page sociogram PDF and the script.

**Answer to John's question: only partly.** The trial layout appears to route less traffic through the Shift Supervisor, but the Supervisor is still the center of the network in every trial session.

- **Primary measure:** Shift Supervisor betweenness averaged 0.46 in the trial layout against 0.65 in the current one. It fell in five of six crews and rose slightly in crew E.
- **Strength of evidence:** suggestive, not proven. The exact test gives p = 0.063, and the interval runs from a fall of 0.31 to a rise of 0.03.
- **What moved (Larry):** in every crew, the Switching Coordinator, Field Dispatch and the two Transmission Operators dealt more directly with each other, up from 19 to 41 exchanges an hour. Their traffic with the Supervisor fell from 35 to 22. Part of that was offset by the Reliability Coordinator, whose traffic with the Supervisor rose from 8 to 13.
- **Cut-off (Paul):** the average falls at every cut-off, but the strength varies. At one event the fall is 0.10, with two crews rising (p = 0.25). At three it is 0.09, with all six falling (p = 0.031). Two events stays the reported result.

**For Denise to check**
- **Test:** I used an exact paired sign-flip test on the six crew differences. A paired t test gives p = 0.012, but it relies on an assumption of normality that six crews cannot support. It is shown for comparison only. The reasoning is on the Comparison sheet.
- **Order:** every crew used the trial layout second, about three months later, so practice cannot be separated from layout. This is the main limit.
- **Observers:** four roles (TOE, SWC, DOL, NTF) changed observer when the consoles moved. The files have no agreement figure between Stephen and Arjun. If one exists, it should go with the results.

**How I handled the data**
- I read the phone lines by layout, because three desks were renumbered for the trial.
- "Largest first" on the link sheet means size of change, whether up or down.
- I added one check outside HF-GL-014, labeled as such. It suggests the higher traffic in trial sessions explains little of the fall.
- The sociograms leave out links under two exchanges an hour, and the cut-off is printed on the page. All 90 links are in the workbook.

Files are in output/:
- TSOC_network_analysis.xlsx
- TSOC_sociograms.pdf
- tsoc_network_analysis.py
