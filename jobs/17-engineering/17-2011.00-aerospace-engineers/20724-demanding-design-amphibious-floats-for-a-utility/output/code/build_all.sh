#!/bin/sh
# Rebuilds everything into ./out . Needs Python 3 (numpy, scipy, ezdxf, openpyxl, matplotlib, reportlab, pymupdf) and LibreOffice.
# E41_INPUTS is the folder with the source files (default ../inputs).
set -e
mkdir -p out
python3 run_results.py "$@"                # about 5 minutes; --keep-damage reuses the flooding cases in results.json
python3 drawings.py out/
python3 make_workbook.py out/raw.xlsx
soffice --headless --convert-to xlsx:"Calc MS Excel 2007 XML" --outdir out/calc out/raw.xlsx
mv out/calc/raw.xlsx out/E41_floats_calculations.xlsx; rm -r out/calc out/raw.xlsx
python3 make_note.py out/E41_floats_calculations.xlsx out/E41_floats_concept_note.pdf
