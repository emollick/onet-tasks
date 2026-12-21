# ampsort 3.0rc1

Release candidate, 6 February 2026. Dmitri Gordon.
Replaces ampsort 2.3 (in production since August 2024).

## Why a 3.0

2.3 only looks for reads that start at the forward tag. The ligation preps we moved to last fall give reads in both directions, so 2.3 throws about half of them away. 2.3 also has the MiFish-U primers written into the code and cannot read degenerate bases, which rules it out for the 16S sediment work.

## New

- **Both read directions.** With `--orient both` (default) a read that does not fit as it stands is reverse-complemented and tried again. Everything in the output is in forward orientation, whichever way it was sequenced. Flipped reads get ` orient=rc` added to the header. `--orient fwd` gives the 2.3 behavior.
- **Any primer pair.** `--fwd-primer` and `--rev-primer`, both typed 5'-3' as ordered. All IUPAC codes are accepted and matched properly: `Y` matches C or T, `V` matches A, C or G, and so on. A degenerate position only counts as a mismatch if the read base is not one of the bases the code stands for. An N in a read always counts as a mismatch.
- **Mismatch limits are options.** `--tag-mm` (default 1) applies to each tag, `--primer-mm` (default 2) to each primer. A tag equally close to two tags on the sheet goes to `no_tag`.
- **Expected-error filter.** `--max-ee` (default 1.0) replaces `--min-meanq`. The expected errors are the sum of 10^(-Q/10) over the trimmed insert. Reads above the limit are dropped. `--max-ee off` turns it off.
- **Length window is an option.** `--min-len` and `--max-len`, defaults 140 and 200 as in 2.3. Both ends are inclusive: an insert of exactly 140 or exactly 200 is kept.
- **Tag jumps are counted.** A read with two good tags in a combination that is not on the sample sheet is reported as `tag_jump`. 2.3 lumped these in with everything else it could not place.
- **.gz in and out.** Input may be `.fastq` or `.fastq.gz`. `--gzip` writes `.fastq.gz`.
- **`--dry-run`** prints the totals and writes nothing, not even the output folder.

## Changed

- Samples with no passing reads no longer get an empty FASTQ.
- `summary.csv` has more columns (below).
- Output folder is now `--out NAME`, default `ampsort_out`.

## Output

| File | Contents |
|---|---|
| `SAMPLE.fastq` | passed reads, tags and primers trimmed |
| `summary.csv` | one row for every sample on the sheet, including samples that got no reads: `assigned, too_short, too_long, high_ee, passed` |
| `run_totals.csv` | reads in each category for the whole run |
| `rejects.tsv` | read ID, reason and sample for every read that did not pass; sample is `-` if the read was never assigned |

If the output folder already exists, results from the earlier run are replaced, same as 2.3.

Each read ends up in exactly one category. They are tested in this order:

`no_tag` > `tag_jump` > `no_primer` > `too_short` > `too_long` > `high_ee` > `passed`

A read too short to hold two tags and two primers is `no_tag`. `assigned` in the summary is everything that got past `no_primer`.

## Sample sheet

CSV with at least `sample_id`, `tag_f` and `tag_r`. Other columns are ignored. Tags are typed 5'-3' as ordered, upper or lower case. Sheets saved from Excel (byte order mark, Windows line endings, stray spaces) are fine.

The run stops before anything is written if a column is missing, a tag has anything but A, C, G and T in it, a sample ID is used twice, or two samples have the same tag pair. If two tags are so close that `--tag-mm` could confuse them, you get a warning and the run goes on.

## Exit codes

`nightly_sort.sh` goes by these, so they matter.

| Code | Meaning |
|---|---|
| 0 | finished |
| 2 | problem with the sample sheet or the options |
| 3 | problem with the FASTQ; the message gives the record number |

## Known limits

- Tags and primers must sit at the very ends of the read. No heterogeneity spacers, no indels.
- FASTQ must be four lines per record, Phred+33.
- One process only.

## Examples

```
python3 ampsort_3.0rc1.py mifish_testset.fastq.gz samplesheet_mifish.csv --out mf_run

python3 ampsort_3.0rc1.py 16s_testset.fastq samplesheet_16s.csv --out 16s_run \
    --fwd-primer GTGYCAGCMGCCGCGGTAA --rev-primer GGACTACNVGGGTWTCTAAT \
    --min-len 240 --max-len 260
```

## Reporting problems

One entry per problem, please, even if it showed up in three places. What helps me most: the exact command, what you expected, what you got, a couple of read IDs I can grep for, how bad you think it is, and where in the script you think it comes from if you can tell.
