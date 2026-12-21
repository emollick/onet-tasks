**From:** Zachary Payne, Customer Technical Services <zpayne@labayefoods.com>
**To:** Svetlana Riley, Bioinformatics <sriley@labayefoods.com>
**Date:** Tuesday, May 12, 2026
**Subject:** FW: Request to extend the Primer Check page

Svetlana, we have agreed to this. Judith's three files are in the inputs folder with version 1.4, Walter's maintenance notes and the control set. Please send me the new page and the CSV, and I will forward them.

Zachary

---

Dear Mr. Payne,

Our laboratory uses your Primer Check page to confirm that our PCR primers will detect the phages found in our whey. We now sequence every isolate, and checking one pair against one sequence at a time is no longer practical. We respectfully request that the page be extended to:

1. Load our contig file (FASTA) and primer list (CSV) and check every pair against every contig in one run.
2. Accept degenerate primers (IUPAC codes, and I for inosine, treated as N).
3. Find products in either orientation, and across the ends of contigs marked circular=true.
4. Allow mismatches. The user should set the maximum per primer (normally 2) and the number of bases at the 3' end where none is allowed (normally 3). Any contig letter other than A, C, G or T counts as a mismatch.
5. Report every product within your size limit, not only the first.
6. Show a grid of contigs against primer pairs with the product sizes. Clicking a result should show the positions, mismatches and product sequence, with the primer sites marked.
7. Export the results as CSV in the enclosed layout for our LIMS.

Ms. Fontenot's bench staff use the single-pair entry daily, so please keep it on the page, working as it does now.

Please return the extended page as a single HTML file, together with the CSV it exports for the enclosed April contigs and primer list at the normal settings.

Sincerely,

Judith Chapman
Director of Technical Services
Kettle Ridge Cheese Company, Plymouth, Wisconsin
