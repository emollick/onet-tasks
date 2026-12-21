Luz,

EP24 is set up in RCGD and all three October runs are loaded. The database, the load workbook and guide v2.4 are ready.

**The load**
- Controls passed on all three runs. 249 specimens loaded, 216 donors were added and two duplicate registrations were merged.
- Eight holds are open: seven from this load and one from September.
- The rare donor view went from 15 donors to 28.

**For Jack** (details are on the Holds sheet)
- **R26-033, wells C05 and D05 look swapped.** Each one conflicts with its own donor's earlier results and fully matches the other donor's. I held both rather than exchange them. They need re-extraction and a rerun.
- **W097826266286** differs from the donor's September specimen only at the Jk(a)/Jk(b) marker. Both specimens should be rerun together.
- **W097826268218** has now failed twice on the same DNA, so it needs a new extraction.
- **W097826277706** is a new low-call failure on R26-036. Please add it to the November list.
- **W097826270708** has good calls but is not in the donor extract. Someone needs to find its registration.

**For Sara**
- There are 11 changed predictions in 10 donors: four V+ to V-, four S+ to S-, two Fy(b+) to Fy(b+w), and one U+ to U+w.
- Donors run only on EP18 keep their old predictions. 144 active donors still read V+ from EP18, which cannot tell V+ VS+ from V- VS+.

**Where the strands are**
- `assay.export_strand` gives the strand each assay reports, and `marker.gene_strand` gives the strand each gene is on. Calls are still stored on the coding strand.
- No existing table or column was renamed or removed, so Hospital Services' queries should run as before.

**Please confirm**
1. Is Fy(b+w) right for donors with two FY\*B copies who carry one c.-67C and one c.265T? The array can't show whether both changes sit on the same copy. I assumed they don't, which is how I read the insert. If they did, the donor would be Fy(b+). This affects KD2608209, which is on Sara's list, and KD1816480. Sara should wait for your answer before relabeling KD2608209.
2. Are the load date of 2026-11-09 and "S. Mitchell" as loader correct? I used them in the load log, version history and guide.

Files are in output/:
- rcgd_2026-10.sqlite
- RCGD_load_2026-10.xlsx
- RCGD_Database_Guide_v2.4.docx
