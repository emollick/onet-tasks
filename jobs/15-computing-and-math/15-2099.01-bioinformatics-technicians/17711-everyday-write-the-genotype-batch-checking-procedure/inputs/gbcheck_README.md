# gbcheck 4.2.0

Checks a genotype batch before it is loaded and released. Runs on `rcgeno01`.
Maintainer: Jonathan Silva. Last edited 2025-11-20.

Two passes per batch. `manifest` runs on the animal list before the plate is
processed. `geno` runs on the GenomeStudio export after scanning. gbcheck never
changes a manifest or an export. It only writes to `30_checks/` and `40_release/`.

## Getting on

    ssh yourlogin@rcgeno01
    module load gbcheck
    gbcheck --version

You need to be in the `genodata` group. If `gbcheck --version` works, you are set up.

## Batch folder

    /srv/genomics/batches/<year>/<batch>/
      00_manifest/   <batch>_manifest.csv        as received
                     <batch>_manifest_c1.csv     first corrected copy, then _c2, _c3 ...
                     <batch>_changes.csv         what was corrected and why (kept by hand)
                     <batch>_SampleSheet.csv     plate layout from the lab
      10_raw/        *.idat, md5.txt             2 idats per well, 192 for a full plate
      20_export/     <batch>_FinalReport.txt     GenomeStudio export
      30_checks/     everything gbcheck writes
      40_release/    written by `gbcheck release`

Batch numbers are RCB, two-digit year, dash, four digits: `RCB26-0007`.

gbcheck reads the highest numbered `_cN` manifest. If there is none it reads the
original. Names that don't fit the pattern (`_c1 (2).csv`, `_c1_final.csv`)
give E12.

## Manifest columns

| column | required | content |
|---|---|---|
| barcode | yes | sample barcode, pattern depends on sample_type |
| sample_type | yes | TSU (ear tissue unit), HAIR, BLOOD, SEMEN |
| animal_id | yes | 15-digit official ID, or breed code + registration number |
| sex | yes | M or F |
| birth_date | yes | YYYY-MM-DD |
| breed | yes | two-letter code, list in config |
| sire_id, dam_id | no | same formats as animal_id |
| plate, well | yes | plate ID, A01 to H12 |
| notes | no | free text, not checked |

Plain CSV, UTF-8. Control wells are not listed in the manifest.

## Commands

    gbcheck manifest BATCH
    gbcheck geno BATCH
    gbcheck status BATCH
    gbcheck resolve BATCH --sample BARCODE --code CODE --action ACTION
                          --by INITIALS [--second INITIALS] --note "TEXT"
    gbcheck release BATCH --by INITIALS [--partial]

Common option: `--config FILE`. The default is `/srv/genomics/config/current.yaml`
unless `~/.gbcheckrc` says otherwise. The config_id used is printed on the first line
of every run.

`manifest` and `geno` can be run as often as you like. Each run replaces the
flags from the last run of the same pass, so a flag fixed in a new `_cN` just goes
away. Resolutions already entered are kept if the flag is still there.

### resolve

`--code ALL` applies to every open flag on that sample. For plate-level flags use
`--sample PLATE`. `--note` can't be empty.

| action | meaning | what `release` does with the sample |
|---|---|---|
| ACCEPT | looked at, good to go | releases it |
| RERUN | genotype again from the same sample, comes back as BARCODE-R1 in a later batch | leaves it behind |
| RESAMPLE | new sample needed from the animal, gets a new barcode | leaves it behind |
| PENDING | waiting on an answer | leaves it behind |
| EXCLUDE | withdrawn | drops it for good |

`--second` is required for ACCEPT on a HOLD and for anything on a STOP. The
software checks that the two sets of initials differ. It doesn't check who they are.

If flags on one sample get different actions, the strictest one counts
(EXCLUDE, RESAMPLE, RERUN, PENDING, ACCEPT).

A resolution can be changed by entering it again. The old line stays in the file.

### release

Writes `<batch>_release_list.csv` and `<batch>_genotypes.txt.gz` to `40_release/`,
loads those genotypes to the database and makes the release files read-only.
PENDING samples that clear later go out by changing the action and running
`release --partial` again. That adds only the new samples, with `_r2` on the file names.

Refusals:

| code | reason |
|---|---|
| R01 | a STOP is open |
| R02 | a HOLD or WARN has no resolution |
| R03 | some samples will be left behind and `--partial` was not given |
| R04 | nothing new to release |

## Flags

Levels: **STOP** affects the plate, nothing can be released. **HOLD** affects the sample.
**WARN** has to be resolved like a HOLD, but one set of initials is enough.

Limits are in the config file, not here.

| code | level | pass | raised when |
|---|---|---|---|
| M01 | HOLD | manifest | a required field is blank |
| M02 | HOLD | manifest | barcode appears more than once (all copies flagged) |
| M03 | HOLD | manifest | barcode doesn't fit the pattern for its sample_type |
| M04 | HOLD | manifest | animal_id doesn't fit either pattern |
| M05 | HOLD | manifest | sex is not M or F |
| M06 | HOLD | manifest | birth_date wrong format, in the future, or over the age limit |
| M07 | WARN | manifest | breed code not in the list |
| M08 | WARN | manifest | sire_id or dam_id given but no genotype on file for it |
| M09 | STOP | manifest | a well is used twice, or an animal is in a control well |
| M10 | STOP | manifest | manifest rows + 2 controls is not the number of rows in the SampleSheet |
| G01 | HOLD / WARN | geno | low call rate |
| G02 | HOLD / WARN | geno | autosomal heterozygosity too high (HOLD) or too low (WARN) |
| G03 | HOLD / WARN | geno | sex from chrX is not the recorded sex (HOLD) or can't be called (WARN) |
| G04 | HOLD | geno | same genotype as a different animal_id, in this batch or on file (both flagged if both in batch) |
| G05 | HOLD | geno | doesn't match the earlier genotype on file for the same animal_id |
| G06 | HOLD / WARN | geno | too many conflicts with sire or dam |
| G07 | STOP | geno | negative control call rate too high |
| G08 | STOP | geno | positive control doesn't match its reference genotype |
| G09 | STOP | geno | too many samples on the plate with a G01 HOLD |

G02 to G06 are not calculated for a sample with a G01 HOLD. They show as blank.

## Files in 30_checks

`<batch>_manifest_flags.csv`, `<batch>_geno_flags.csv`: one line per flag.
`<batch>_geno_checks.csv`: one line per well with the numbers behind the flags.
`<batch>_resolutions.csv`: every `resolve`, with time and initials.
`gbcheck.log`: every run.

Columns in `_geno_checks.csv`: `x_het` is chrX heterozygosity outside the PAR. `dup_of` and
`dup_conc` are the closest match to a different animal, filled only if it is over the limit.
`prior_conc` is filled only if the animal has been genotyped before. `sire_called` /
`dam_called` are panel SNPs called in both animal and parent, `sire_conf` / `dam_conf`
the number that conflict. For the positive control, `prior_conc` is concordance with the reference.

## Exit status

0 no flags. 1 WARN only. 2 at least one HOLD or STOP. 3 did not run.

## It did not run

| code | message | usual reason |
|---|---|---|
| E11 | batch folder not found | typo, or wrong year folder |
| E12 | can't tell which manifest to use | file name off pattern, or no manifest |
| E13 | array in export is not the array in config | old `--config` or an old path in `~/.gbcheckrc` |
| E14 | column missing in manifest or export | header renamed, or wrong GenomeStudio report template |
| E15 | checksum problem in 10_raw | copy not finished, or md5.txt missing |
| E16 | batch is locked by another user | someone else has a run going. The lock clears itself when the run ends, or after 30 minutes |

When `geno` runs it checks `10_raw` against `md5.txt` first. To do it by hand:

    cd /srv/genomics/batches/2026/RCB26-0007/10_raw
    md5sum -c md5.txt --quiet

No output means every file is good.
