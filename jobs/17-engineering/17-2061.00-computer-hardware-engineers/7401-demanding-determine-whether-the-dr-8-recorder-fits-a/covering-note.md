Wanda,

I've done the memo, the workbook, and the database with its loader script. We can't say yes to the payload as they asked for it. We can say yes if High Divide gives up two things:
- **High grid:** both IR cameras at 75 Hz instead of 150.
- **Low pass:** RGB overlap at 60% instead of 80%.

That yes rests on calculation from the July runs. Don't ask for 12-bit IR, because it saves nothing on disk. Lidar off isn't needed, and it isn't enough to replace the RGB change.

| On disk, MB/s | As asked | Most it can take | With the two changes | What sets the limit |
|---|---|---|---|---|
| High grid | 1,368 | 978 | 935 | Drive heat in thin air |
| Low pass | 1,651 | 1,458 | 1,408 | Ring buffer during a drive pause |

**Two things we can't promise yet:**
- **Drive temperature at 16,500 ft.** With the changes I calculate 69.4 °C against a limit of 70.9. That uses the safest assumption about thin air, but nothing has been tested at altitude.
- **The loss rate (R-07).** July gives 42.5 usable hours with no recorder loss, and the requirement needs about 230.

**Before Friday:** please have someone book Santa Susana, since they need a week's notice. The loss-rate soak should start Friday afternoon to finish before our chamber is taken on the 19th. That timing assumes both recorders fit in the chamber together, so please check with Eric.

**For you only.** The memo is safe to send Patricia, but it doesn't say that these points differ from Eric's quick read:
- **Ring "never over 50%":** the log skips rows once the ring is about half full. Rebuilt from the byte counts, it reached 75% at 1,500 MB/s.
- **Run 7 (no drops at 50 °C):** that cartridge has older drives that slow down at a higher temperature. High Divide's cartridges have the newer ones.
- **Run 8:** this was heat, not the latch. The drive's own counters show it slowed itself six times, so keep the run.
- **2.25 GB/s:** that average includes the fast start of a new cartridge. The field figure is 2.09.

I dated the memo Thursday the 13th. To add runs, Eric numbers on from R17 and reruns the script. The steps are at the top of the file.

Files are in /work/output:
- DR8_High_Divide_memo.docx
- DR8_N417HD_R01-R07_workbook.xlsx
- dr8_runs.db
- load_dr8_runs.py
