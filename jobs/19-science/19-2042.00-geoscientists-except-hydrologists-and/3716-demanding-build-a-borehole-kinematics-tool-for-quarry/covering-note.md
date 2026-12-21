Rachel,

BHKIN 1.0 is built and run for Plant 31. The release note is two pages. Three acceptance tests passed and **T2 failed**.

**Where the sectors stand**

| Sector | Planned | Status | Steepest acceptable |
|---|---|---|---|
| N2 | 80° | Accept, but a thin pass | 82° |
| W1 | 80° | Accept | 89° |
| N1 | 80° | Reduce | 66° |
| E1 | 80° | Reduce | 70° |
| E2 | 80° | Reduce | None from 55° to 90° (toppling) |
| S1 | 80° | Not assessed | No number |
| S2 | 75° | Not assessed | No number |

**For Jorge**
- **S1:** he should not lay it out at 80° on this run. Both holes there are vertical, and they mostly miss the near-vertical joints seen in the old cut.
- **Rig slot:** yes, but not as staked. From the same stake, drill toward 185° grid at 60° below horizontal, for 300 ft. As laid out, the hole runs too close to parallel with the joints it has to measure.
- **Timing:** at Foothills' October pace, results come about January 22, after the January 18 blast. Either get the structure picks within two or three days, or move S1.

**T2:** 19 of 21 values miss the 2023 memo by more than 0.5 points. The old script applied declination twice and counted rock fabric as joints. It also made no correction for sampling bias. When I prepare the data the old way, the new code matches all 21 memo values.

**To rerun:** unzip `bhkin_1.0.zip`, open a terminal in that folder, and type `python -m bhkin plant31/plant31.toml results`. My rerun from a clean folder matched `plant31_results.zip` byte for byte. I ran it in full only on Python 3.13. A different matplotlib version can change the plot files' bytes, so compare the CSV, JSON and log files first.
- I put unaltered copies of the five input files in the zip so it runs as it stands.
- The time stamp in the results is fixed in the configuration so that reruns match.

**Questions for you**
1. Will you sign with T2 failed? I recommend replacing that test and withdrawing memo DM-23-K1.
2. Does S1 wait for the hole?
3. Who takes the E2 design decision? Flattening the face does not fix it.
4. Do you accept my rule for "not assessed"? FS-114 gives none, and a stricter one would also leave N1 and N2 without a finding. The README explains it.
