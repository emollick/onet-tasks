**#quant-library** | Norquist-Lowry Grain Company, Minneapolis
Monday, June 15, 2026

**Elizabeth Robinson** 8:42 AM
Good morning, Jin. The covariance specification (QL-2026-14, version 1.1) was approved last week, and I would like you to build the module for the nlq library. Alejandra's document is attached, together with the current library code, the contributing guide, and the data for the baseline run.

**Elizabeth Robinson** 8:44 AM
Please hand over the following by Thursday at noon, as the office is closed on Friday:

1. `nlq/covariance.py`, complete, with the public interface in section 4 of the specification
2. `tests/test_covariance.py`
3. `nlq/__init__.py`, updated for release 1.8.0
4. `cov_baseline_20260612.xlsx`, the baseline run described in section 6

**Vincent Willis** 8:51 AM
Good morning. I will merge the files as you send them, so please follow CONTRIBUTING.md. The point that matters most to me is the restriction to numpy and pandas, because this will run on the overnight batch servers. `returns.py` and its tests are a fair guide to house style. Please leave `_common.py` and `returns.py` as they are.

**Priya Barnes** 9:03 AM
Thank you, Jin. Market Risk will load the baseline workbook on Thursday afternoon and compare it with our own figures. Please make sure that its numbers come from the module itself, and that the matrices are stored as values with tickers along both edges. We will also call `build_covariance` directly, so clear docstrings would be appreciated.

**Elizabeth Robinson** 9:06 AM
Thank you both. Jin, the files are in the project folder, laid out as they sit in the repository.
