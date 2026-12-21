# Flex Hours protocol 1.0: reference code

Python 3.8 or later. No packages to install, no network.

    python3 test_flexhours.py          # about 30 s: vectors, rule checks, why v0.4 changed
    python3 make_vectors.py            # rebuilds vectors/flexhours_v1.0_vectors.json, byte for byte
    python3 run_pilot.py mdms_event_extract.xlsx --ledger pilot_ledger_export.jsonl
                                       # about 3 min: makes and checks all 18 pilot settlements

| File | What it is |
|---|---|
| `flexhours.py` | Curve, commitments, credit proof, settlement proof, release gate |
| `channel.py` | The chaincode rules as an in-memory model, with the spec's error codes |
| `headend.py` | The Company's side (make) and the aggregator's side (check) |
| `run_pilot.py`, `make_vectors.py`, `test_flexhours.py` | The three commands above |
| `vectors/flexhours_v1.0_vectors.json` | Test vectors. Invented customers and keys; may go to aggregators |
| `vectors/pilot_18_proofs.json` | The 672 pilot credit proofs, no amounts. For load tests |
| `go_check/main.go` | Optional. Checks both files with the Go standard library only, and times it |

`run_pilot.py` also writes `pilot_18_results.csv`, by default to `../internal_figures`.
That file has the amounts. It is customer energy usage data: do not pass it on with the code.
Each run draws new blinding, so `pilot_18_proofs.json` differs from run to run.

The pilot meter keys are not used and must not be added. They still open the pilot ledger.

This code is not constant time and has not run on Fabric. It shows what is correct; it is not for production.
