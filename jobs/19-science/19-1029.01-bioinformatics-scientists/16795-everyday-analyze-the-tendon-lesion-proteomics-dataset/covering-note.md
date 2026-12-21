Hi Brenda,

The ERI-2409 lesion versus adjacent normal analysis is done, following plan v1.2. I've attached the results workbook, the five figures, the methods and results text (two pages), and the Python script behind them.

**For Ingrid: what differs, and how much is blood**
- **Overall:** 76 of 1,067 tested proteins differ by at least twofold, 62 higher and 14 lower in the lesion.
- **Blood:** 36 of the 62 increases are red cell, plasma or white cell proteins. All but one lose significance once blood content is adjusted for.
- **What remains:** 36 proteins hold up after adjustment, 26 higher and 10 lower, and 29 of them are matrix proteins or their regulators.
    - **Higher in the lesion:** aggrecan, HAPLN1, collagens II and XI, tenascin-C, periostin and HTRA1.
    - **Lower in the lesion:** MMP3, CLEC3A, lubricin, thrombospondin-4 and tenascin-X.
    - **No clear change:** collagen I.
- **Caution on the adjustment:** a protein that loses significance is not necessarily from blood. Five of them, including PLOD2 and FABP4, kept most of their change but became less certain.

**The comparison covers 13 patients, not 14.** PT09's normal biopsy, the tiny piece Miguel flagged, gave 445 proteins against a pass mark of 697. The plan then removes the whole pair. For PT04's lesion I used the reinjection.

**For Adaeze, before Friday's order**
- **Panel:** 33 proteins qualified, so the PRM tab has the 20 for the panel and 13 ranked reserves.
- **Peptide sequences are still needed:** the files I had give only peptide counts. She will need the precursor-level report from Miguel to choose what to order.
- **S100B (rank 20):** it has only three peptides, the plan's minimum. The first reserve, COL3A1, has 62.
- **SPP1 and TIMP3:** both held up after blood adjustment but have two peptides each, so the plan's rule leaves them out.

**For Samantha:** I had no R here, so I wrote the limma and cameraPR calculations in Python. The model fits match a separate statistics package, but I haven't compared the final results with limma itself. A quick run in R before submission would settle that.

The figure legends are on the last page of the PDF. Ingrid will need to add references for DIA-NN, limma and cameraPR.

Files are in output/:
- ERI2409_results.xlsx
- ERI2409_figures.pdf
- ERI2409_methods_results.docx
- ERI2409_analysis.py
