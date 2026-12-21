"""Command line: ``python -m calico_curves --inputs DIR --config FILE --out FILE``."""
import argparse
import time

from .figures import figures
from .workbook import build, load_config


def main(argv=None):
    """Fit, project and write the results workbook named in the config."""
    p = argparse.ArgumentParser(prog="calico_curves", description="Build the credit curve results workbook.")
    p.add_argument("--inputs", required=True, help="folder holding the files named in the config")
    p.add_argument("--config", required=True, help="run config, e.g. config/run_2026Q3.json")
    p.add_argument("--out", required=True, help="workbook to write")
    p.add_argument("--figures", help="optional folder for the model note charts (PNG)")
    a = p.parse_args(argv)
    t = time.time()
    r = build(load_config(a.config), a.inputs, a.out)
    if a.figures:
        figures(r, a.figures)
    print(f"done in {time.time() - t:.0f} s")
    return r


if __name__ == "__main__":
    main()
