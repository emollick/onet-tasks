Leticia,

The Fill Rate Dashboard specification is done: BI-SPEC-2026-041, version 1.0, draft for review, dated July 17. It's on BI-TPL-04 with all 13 sections filled in, and the sign-off block has names only.

**Week 27, old against new (Tyrone's extract)**

| | Shorts Report | New fill rate | Target | Status |
|---|---|---|---|---|
| Company | 98.94% | 96.33% | 96.5% | Amber |
| Albuquerque | 99.41% | 96.38% | 97.0% | Amber |
| El Paso | 98.37% | 95.55% | 96.5% | Amber |
| Lubbock | 99.05% | 97.36% | 95.0% | Green |

- **Why it drops:** Measuring against the cutoff quantity takes off 2.66 points. Taking out the customers' own cuts gives 0.86 back, and not counting substitutes takes off 0.84. Section 10 walks through all 11 steps, by DC.
- **Don't quote these as company results:** The extract covers only 65 customers.
- **Contracts:** C-2231 (High Mesa) is red at 94.89% against 96%, C-2252 is amber, and the other four are green.

**How far it's tested:** I worked out the section 11 values two separate ways and they agree. The source query reproduces them, but I ran it in SQLite, not SQL Server. The DAX has not been run. Week 27 is the first week of both the period and the quarter, so it can't test the period and quarter figures. Section 11 has Marcus check those on week 26.

**For Monday's review**
1. **Adjusted fill rate (Carl, Jamal):** I took "leaves out" to mean vendor shorts come off the cases ordered. Adding them to shipped instead gives 98.06% rather than 98.03%, and no week 27 status changes. Jamal should check the wording in C-2252 and C-2263.
2. **Contract Sales access (Jamal):** The team has six people, but only Sean's and Jamal's sign-ins are in the contract table. Anyone else in the contract group would see an empty report.
3. **EDW connection (Marcus, Tyrone):** They need to confirm Power BI can reach the EDW. It's the only open item that holds up the build.
4. **Tuesday PDF (Marcus):** He should confirm our Power BI license can email page 1 alone as a PDF. This could hold up go-live.

Section 12 lists my other readings where the notes were silent, each with someone to approve it. It also marks the owners and dates I proposed, including you as owner of the two page-header items.

Soo-ah
