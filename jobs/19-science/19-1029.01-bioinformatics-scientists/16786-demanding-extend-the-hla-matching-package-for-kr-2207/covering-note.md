Olga, the release is ready: the package, the two output files and a two-page release note. The study command ran on the full cohort and placed 319 of the 361 pairs in a certain group.

**Please make sure Kenneth sees this today.** The nightly `cord` search is unchanged, byte for byte. While checking it I found a fault that was already there: it counts null alleles, which are not expressed, as full antigens. Scores come out wrong for three patients in the 31 August search file: CS-26-0637, CS-26-0680 and CS-26-0724. For CS-26-0637, both units listed at 6/6 should be 5/6. Those searches need review by hand, and the units are listed in the note. I did not correct it, because that needs a change request.

| Group | Pairs |
|---|---|
| M10_DPM | 31 |
| M10_DPP | 88 |
| M10_DPN_GVH | 33 |
| M10_DPN_HVG | 29 |
| M9 | 93 |
| EXCL | 45 |
| PENDING | 39 |
| HOLD | 3 |

**Repeat typing:** the 32 samples are certain to settle 32 of the 42 open pairs, and no other set of 32 settles as many. Of the other ten, four have no place left in the run and six have no usable DNA.

**Please confirm before the run:**
1. **Is it right to set aside patient blood taken after transplant?** It carries the donor's type. I excluded 23 such reports and kept such DNA off the list. Using the reports would change 14 pairs.
2. **Is it right to count a person with a null allele as homozygous for the other allele?** The opposite rule would also change 14 pairs.

**For Emeka:** the data dictionary needs a stage code for repeat typing before the November results arrive. Without it the two HOLD pairs on the list stay on HOLD. Dakota then has a small code change to make, described in the README.

**Checks:** a second program, written separately, agreed on all 361 pairs and the same 32 samples. I tested on Python 3.11 to 3.13, not on your server or on 3.9. The zip includes the coded study data, so please store it accordingly.

I dated the note and changelog 23 October.

Files are in output/:
- hlamatch-1.7.0.zip
- pair_match.csv
- retype_list.csv
- release_note.docx
