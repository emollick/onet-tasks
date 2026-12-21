# TSS1 reference code

Needs Python 3.11+, `cryptography`, and `openpyxl` (only to read the pilot register).

| Run | What it does |
|---|---|
| `python walkthrough.py` | The six steps, with who can open what after each, then the attempts that must be refused. Exit code 0 if every check passes. `--test` uses the fixed values in `test_vectors.json` |
| `python check_vectors.py` | Rebuilds every value in `../test_vectors.json` without using `tss_seal.py` |
| `python make_vectors.py` | Writes `../test_vectors.json` again (same bytes each time) |
| `python tests.py` | HPKE against the library's own, a lost desk card, 14 people, 180 MB |

| File | |
|---|---|
| `tss_seal.py` | The protocol. Reuse this |
| `fakes.py` | In-memory cards, ledger, file host and key shelf. Replace these |
| `refusals.py` | The attempts that must be refused |
| `pilot_data/` | Copies of the pilot register, test cards and sample PDFs |

Not for live use as is: `TestRandom` in `walkthrough.py` gives known values, and the
fake card signs with RFC 6979 so that the vectors come out the same each time.
