"""
Checks the weighting code against Frank's 2025 county survey weights.

Run this whenever weighting.py or hccs_2026_weighting.py changes. It weights the
2025 data from scratch and compares:
  1. every weight with Frank's wt_final (must be within 0.01 on every case)
  2. every figure in the weighting summary with Frank's 2025 workbook
It ends with PASSED or FAILED and leaves no files behind.

It uses the codes in hccs_2026_weighting.py, so it checks those too. Keep the
two files together.
"""

import tempfile
from pathlib import Path

import openpyxl
import pandas as pd

from hccs_2026_weighting import COLUMNS, INPUT_FOLDERS, raking_variables
from weighting import (WeightingError, find_file, headline_results, read_data,
                       read_headlines, read_sample, read_targets, weight_survey,
                       write_summary)

DATA_FILE = "hccs_2025_data_weighted.csv"
SUMMARY_FILE = "hccs_2025_weighting_summary.xlsx"
TARGETS_FILE = "hccs_targets_and_sample.xlsx"
CODEBOOK_FILE = "hccs_codebook.xlsx"

TOLERANCE = 0.01


def compare_weights(data, result):
    """Return a list of the cases where the weights differ."""
    frank = pd.to_numeric(data["wt_final"], errors="coerce")
    ours = result.wt_final
    both = frank.notna() & ours.notna()
    gap = (ours - frank).abs()
    wrong = data.index[(both & ~(gap <= TOLERANCE)) | (frank.notna() != ours.notna())]
    print(f"Weights: {both.sum()} completes compared. Largest difference "
          f"{gap.max():.4f} (limit {TOLERANCE}).")
    print(f"         {(frank.isna() & ours.isna()).sum()} partials blank in both.")
    return [f'case {data["caseid"][i]}: Frank "{data["wt_final"][i]}", '
            f"this code {ours[i]:.4f}" for i in wrong]


def compare_summaries(frank_path, our_path):
    """Return a list of the cells where the two workbooks differ."""
    frank, ours = openpyxl.load_workbook(frank_path), openpyxl.load_workbook(our_path)
    wrong, checked = [], 0
    if frank.sheetnames != ours.sheetnames:
        return [f"sheets: Frank {frank.sheetnames}, this code {ours.sheetnames}"]
    for name in frank.sheetnames:
        a, b = frank[name], ours[name]
        for row in range(1, max(a.max_row, b.max_row) + 1):
            for column in range(1, max(a.max_column, b.max_column) + 1):
                x, y = a.cell(row, column).value, b.cell(row, column).value
                if x is None and y is None:
                    continue
                checked += 1
                numbers = all(isinstance(v, (int, float)) for v in (x, y))
                if not (abs(x - y) <= TOLERANCE if numbers else x == y):
                    wrong.append(f"{name} {a.cell(row, column).coordinate}: "
                                 f"Frank {x!r}, this code {y!r}")
    print(f"Summary: {checked} cells compared.")
    return wrong


def main():
    data = read_data(find_file(DATA_FILE, INPUT_FOLDERS))
    targets_path = find_file(TARGETS_FILE, INPUT_FOLDERS)
    codebook_path = find_file(CODEBOOK_FILE, INPUT_FOLDERS)
    frank_path = find_file(SUMMARY_FILE, INPUT_FOLDERS)

    result = weight_survey(data, raking_variables(data, tenure=False),
                           read_targets(targets_path, "2025 targets"),
                           read_sample(targets_path, "2025 sample"), **COLUMNS)
    headlines = headline_results(data, result, read_headlines(codebook_path))

    print("2025 check")
    wrong = compare_weights(data, result)
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "summary.xlsx"
        write_summary(path, result, headlines,
                      title="Hidalgo County Community Survey 2025",
                      client="Arroyo Colorado Community Foundation",
                      field_dates="July 14 to August 24, 2025",
                      weighted_by="Frank Jacobs", date_weighted="September 5, 2025")
        wrong += compare_summaries(frank_path, path)

    if wrong:
        more = f"\n  and {len(wrong) - 20} more" if len(wrong) > 20 else ""
        raise SystemExit("\nFAILED. Do not use the code until this is explained.\n  "
                         + "\n  ".join(wrong[:20]) + more)
    print("\nPASSED")


if __name__ == "__main__":
    try:
        main()
    except WeightingError as problem:
        raise SystemExit(f"\nFAILED. The 2025 data could not be weighted.\n\n{problem}\n")
