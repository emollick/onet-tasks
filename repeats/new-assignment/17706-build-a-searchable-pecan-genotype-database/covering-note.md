The application is ready as one .zip file, with all four runs and the accession log already loaded. It opens as a page in the browser and uses only Python and openpyxl, which the front-desk computer already has. I tested it with Python 3.12 and Chrome, but not on Windows. Please start it once on the front-desk computer on Friday before Leilani relies on it.

To start it, extract the .zip and double-click **Start Pecan Search**. `README.txt` covers starting and loading a new run.

**What is loaded**

The controls were accepted in all four runs. I recalculated every client result separately from the raw exports, and it agreed with the application.

| Reported result | Client samples |
|---|---|
| Confirmed | 81 |
| Identified | 11 |
| Different cultivar | 9 |
| Review | 2 |
| No reference match | 7 |
| Insufficient data | 4 |
| Awaiting run (order 26-003) | 8 |
| Not in log (P26-0009) | 1 |

**For Curtis**
- **Review:** P25-0446 differs from Western at one marker, and P25-0498 differs from Desirable at one marker. Both await your decision.
- **Possible new alleles:** three samples with no reference match each have a strong peak about 1 bp from the nearest bin. I left them unscored as "Off bin", as SOP-07 requires:
  - P25-0419, OGC-023, 239.86 bp
  - P25-0459, OGC-063, 193.18 bp
  - P25-0463, OGC-045, 255.10 bp
- **Conflict:** P25-0427 reads 156/156 in October and 156/158 in November at OGC-042. It is still Confirmed as Cape Fear on its other 10 scored markers.

**For Leilani**
- P26-0009 matches Curtis (the cultivar). Its reported result will appear once you enter it in the log and load the log.
- A complete cultivar name finds only that cultivar. "Schley" therefore does not bring in samples received as "Western Schley", which are Western.

**Where SOP-07 is silent, I assumed the following. Please correct any that are wrong.**
- Cultivars with equal differences are ranked by the number of markers compared, then by name.
- A run with no PC or NTC well is not accepted.
- A sample typed only in a run that was not accepted shows "Insufficient data".
- A Review sample leaves "Cultivar found" blank, so that a near match is not read to a client as a result. The closest cultivar is named on the sample page.

The database stays on the front-desk computer, so Curtis's new runs must be loaded there.

The file is `/work/output/Pecan_Sample_Search.zip`.
