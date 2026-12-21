Astrid,

STR Match 2.0 is ready, along with the run 0417 calls exported from it. Both controls pass, and all 19 samples (2800M included) are in both files.

**Run 0417:** 11 samples are CONFIRMED. The other eight are:

| Sample | Declared line | Call | Why |
|---|---|---|---|
| S26-0616 | ICR-0034 ICR-LU17 | OTHER_LINE | 98.2 against HeLa, 34.0 against its declared line |
| S26-0624 | new deposit | OTHER_LINE | 100.0 against HEK293 |
| S26-0617 | ICR-0044 ICR-PR07 | REVIEW, mixture flag Y | 82.5 against K-562, 74.6 against its declared line |
| S26-0618 | ICR-0043 ICR-LU18 | REVIEW | 85.7 against its declared line |
| S26-0619 | new deposit | NO_MATCH | Highest score is 50.0 |
| S26-0620 | ICR-0012 ICR-CO10 | NO_MATCH | 44.0 against its declared line |
| S26-0621 | ICR-0025 ICR-BL17 | INSUFFICIENT | Only 5 loci called; the re-extraction, S26-0621-RR, is CONFIRMED |
| S26-0625 | ICR-0006 ICR-KI11 | INSUFFICIENT | Only 7 loci can be compared with its declared line |

Three points for Wanda's check:
- **S26-0617:** every allele is explained by ICR-PR07 plus K-562, and both profiles are fully present. That suggests K-562 contamination.
- **S26-0625:** it matches its declared line at all 7 comparable loci. A CSF1PO call would bring it to the 8 the SOP needs. LIMS will show ICR-0012 at 40.0 as its best match, because the layout allows only entries with 8 or more loci there.
- **S26-0615:** it is CONFIRMED as ICR-0019, but its subline ICR-0022 scores higher (100.0 against 97.8). The SOP says this does not change the call.

**New panels:** the page reads the release from the file name, so keep the form `ICR_reference_panel_2026-2.csv`. A loaded panel lasts until the page is closed. I added a "Save page with this panel" button, which makes a copy for the shared drive with that panel built in.

**Where the SOP is silent, I chose the following. Please confirm or correct:**
1. A sample missing from the submissions file is scored and shown, but held back from the CSV. With an empty declared accession, LIMS would read it as a new deposit. The same applies to a sample that appears twice in the export, or that has conflicting declared lines.
2. A missing control rejects the run, the same as a failed one.
3. An off-ladder peak alone in the NTC passes, with a warning on the page.

**Testing:** a separately written script gave exactly the same CSV for this run, and for 1,800 made-up samples. I tested in Chrome on Linux only, where the page made no network requests. Before release, please open it once from the shared drive in Chrome and in Edge on a lab PC, and have Walter try the CSV in the LIMS import.

Files are in output/:
- str_match_v2.0.html
- run0417_calls.csv
