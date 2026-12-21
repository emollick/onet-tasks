Sandra, SoilTrack 2.7.0 loads Helion files, and the H261014A export is ready for Leticia. `import-icp` is the same command for both machines and works out which one a file came from. All 45 tests pass. The Norvane files I have give the same results, exports and reports as in 2.6.1.

**Before Monday**
1. Put 2.7.0 on both PCs. A PC still on 2.6.1 would keep printing "Norvane" on every report.
2. Back up the database, then run `migrate` once. It marks every run already loaded as Norvane 730.
3. Load `H261014A.csv`. I only loaded it into a copy of the dev database, not production.

**H261014A: 48 samples, 11 results held**
- **Boron, 26-11873 to 26-11882:** the 14:46 CCV read 86.8% for B, so B is held on all ten. That is every sample in Mossy Island (Q26-0871), and their boron will print "pending" until it is rerun.
- **Calcium, 26-11871:** it was over range and has no rerun.
- **5x reruns:** these were used for Ca on 11 samples, and also for Mg on 26-11845 and 26-11848. Everything else kept its first reading.
- **Zinc, 26-11868:** the bench duplicate differs by 29%. The Norvane shows 28% on the same pair, so it isn't the Helion.

**Leticia**
- Where both machines have a number, the median difference is within about 1% for every element. The largest single difference is 9%, for Na on 26-11856.
- The Norvane held Ca on 12 samples, so those have nothing to compare.
- The Helion's lower B limit means a few samples show a number where the Norvane shows "<0.20".
- The instrument is saved in the `instrument` column of the `runs` table. No SoilTrack command displays it yet; tell me if you want one.

**Ashley, please check these choices**
- A rerun counts only if its DF is higher than the first tube's. If the 5 isn't entered, the element is held and the import says so.
- If a tube is rerun more than once, the last good rerun is used.
- A file exported with weight/volume correction on is refused.

**Grower report:** the footer names only the machines behind the numbers printed. Bear Slough (Q26-0866) now reads "the Norvane 730 and the Helion 500". If a report has no ICP numbers yet, it names no machine.

Files are in output/:
- soiltrack-2.7.0.zip
- H261014A_export.csv
