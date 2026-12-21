# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## EF-2024-017\_schedule\_A\_rev\_B.pdf

[Open the file](inputs/EF-2024-017_schedule_A_rev_B.pdf) · PDF, 40 KB

```
--- page 1 of 2 ---
Estancia Fund for Basic Mathematics
1120 Paseo de Peralta, Suite 4, Santa Fe, New Mexico 87501
Award EF-2024-017. Schedule A: Statement of Work
Awardee
Manzano Algebra, LLC, Albuquerque, New Mexico
Project title
Random generation in classes of finite groups
Principal investigator
Peggy Le
Program officer
Sara King
Period
1 July 2024 to 30 June 2026
Amount
$148,500, the last $22,000 payable on acceptance of the final paper
Schedule revision
B, 9 September 2024
1. Purpose
The Fund supports research in pure mathematics by people working outside universities. The 
purpose of this award is to find how many random elements are needed, on average, to generate a 
finite group G in each of three classes of groups, when the number of draws is compared with d(G), 
the least number of elements that can generate G.
2. Tasks
Task 1. Nilpotent groups. Bound the expected number of draws by d(G) plus a constant, and find 
the best constant.
Task 2. Dihedral groups. Find the expected number of draws for dihedral and generalized dihedral 
groups, and the best upper bound over all dihedral groups.
Task 3. Supersoluble groups.
(a)
Decide whether a bound of the form “d(G) plus a constant” holds for all finite supersoluble 
groups. If it does, find the best constant. If it does not, give the sharp bound that takes its 
place, name the invariants of the group on which that bound depends, and say what survives 
of the original form and under what hypothesis.
(b)
In terms of the same invariants, find the least number of random elements that generates 
every such group with probability bounded away from zero.
Task 4. Final paper. One self-contained paper covering Tasks 1 to 3.
3. Standards for the final paper
3.1 Proof. Every result stated as a theorem is to be proved in the paper or quoted with its source. 
Anything not proved is to be labelled as a conjecture or as numerical evidence.
3.2 Sharpness. “Best possible” is to be proved, and the paper is to say whether the bound is 
attained.
3.3 Constants. Each constant is to be given by a formula and to six decimal places. Where a bound 
depends on integer parameters, tabulate it for d(G) ≤ 5. State how the numerical error was 
controlled.
3.4 Earlier work. Results that were known before this award are to be credited to their authors in the 
text. If a full citation cannot be confirmed by the delivery date, give author and approximate year and 
mark the entry as unconfirmed.
3.5 Negative results. A proof that an expected result is false satisfies a task in the same way as a 
proof that it is true.
EF-2024-017, Schedule A, rev. B   1

--- page 2 of 2 ---
3.6 Length. No more than 20 pages, with an abstract of no more than 200 words, 2020 Mathematics 
Subject Classification codes, and the acknowledgment “This work was supported by the Estancia 
Fund for Basic Mathematics under award EF-2024-017.”
4. Delivery
The final paper is due at the Fund by 5:00 p.m. on Tuesday, 30 June 2026. The Fund sends it to one 
outside reader, who is a specialist in finite group theory. Payment follows acceptance.
5. Public statements
The Fund describes completed awards in its annual report. The awardee checks the description 
before it is printed.
For the Fund: Sara King
For the awardee: Peggy Le
Signed 9 September 2024
Signed 11 September 2024
EF-2024-017, Schedule A, rev. B   2
```

## census\_README.txt

[Open the file](inputs/census_README.txt) · text, 2 KB

```
census_supersoluble_1000.csv
Lucas Huang, 18 May 2026 (run 4)

WHAT IS IN IT
All groups G = V x| H (semidirect product) of order at most 1000 where
  H is abelian,
  V is a direct sum of non-trivial one-dimensional modules for H, over
  one or more primes. V = 0 is allowed, so every abelian group is in.
One row per isomorphism class, 7795 rows. In every case G' = V and
G/G' = H. These are all supersoluble. Groups with non-abelian G', or
with G' not of square-free exponent, are not in the list (D_9 is not).

COLUMNS
id       SC number, in order of group order
order    |G|
H        invariant factors of H, each dividing the next. 2x6 is C2 x C6
V        order of V, by prime. 3^2.5 means 9 * 5
weights  how H acts on V. "3: (0,1)^2 (1,0); 5: (2,0)" means that at
         p = 3 there are two summands with weight (0,1) and one with
         weight (1,0), and at p = 5 one summand with weight (2,0).
         Weight (a1,...,ar): generator i of H multiplies by
         z^(ai (p-1)/ni), with ni the i-th invariant factor and z a
         fixed primitive root mod p
name     filled in for cyclic, other abelian and dihedral groups.
         D_n has order 2n
d        minimal number of generators
P1..P6   probability that 1..6 random elements generate G
e        expected number of draws, formula (1) of the paper
excess   e - d

P and e are computed from Lemma 2.2 of the paper and rounded to six
places. Checked against direct counts over all k-tuples, or a random sample
of them, for eight small groups with k = 2 or 3. No disagreement.

LARGEST EXCESS FOR EACH d
   d   groups   largest    id (one of them, if tied)
   0       1   0.000000   -
   1     999   1.455989   SC00942
   2    4442   2.101074   SC07541
   3    1641   1.974219   SC04360
   4     493   1.832661   SC06410
   5     154   1.674046   SC06396
   6      47   1.601234   SC03693
   7      13   1.599713   SC05421
   8       4   1.603067   SC05418
   9       1   1.604741   SC03167

Order 1000 took a few seconds. Order 2000 would be no trouble, but the
number of rows gets silly and the top of the table hardly moves.
```

## census\_supersoluble\_1000.csv

[Open the file](inputs/census_supersoluble_1000.csv) · CSV table, 765 KB

| id | order | H | V | weights | name | d | P1 | P2 | P3 | P4 | P5 | P6 | e | excess |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SC00001 | 1 | 1 | 1 |   | C\_1 | 0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 0.0 | 0.0 |
| SC00002 | 2 | 2 | 1 |   | C\_2 | 1 | 0.5 | 0.75 | 0.875 | 0.9375 | 0.96875 | 0.984375 | 2.0 | 1.0 |
| SC00003 | 3 | 3 | 1 |   | C\_3 | 1 | 0.666667 | 0.888889 | 0.962963 | 0.987654 | 0.995885 | 0.998628 | 1.5 | 0.5 |
| SC00004 | 4 | 2x2 | 1 |   | abelian | 2 | 0.0 | 0.375 | 0.65625 | 0.820312 | 0.908203 | 0.953613 | 3.333333 | 1.333333 |
| SC00005 | 4 | 4 | 1 |   | C\_4 | 1 | 0.5 | 0.75 | 0.875 | 0.9375 | 0.96875 | 0.984375 | 2.0 | 1.0 |
| SC00006 | 5 | 5 | 1 |   | C\_5 | 1 | 0.8 | 0.96 | 0.992 | 0.9984 | 0.99968 | 0.999936 | 1.25 | 0.25 |
| SC00007 | 6 | 2 | 3 | 3: (1) | D\_3 | 2 | 0.0 | 0.5 | 0.777778 | 0.902778 | 0.95679 | 0.980324 | 2.9 | 0.9 |
| SC00008 | 6 | 6 | 1 |   | C\_6 | 1 | 0.333333 | 0.666667 | 0.842593 | 0.925926 | 0.964763 | 0.983025 | 2.3 | 1.3 |
| SC00009 | 7 | 7 | 1 |   | C\_7 | 1 | 0.857143 | 0.979592 | 0.997085 | 0.999584 | 0.999941 | 0.999992 | 1.166667 | 0.166667 |
| SC00010 | 8 | 2x2x2 | 1 |   | abelian | 3 | 0.0 | 0.0 | 0.328125 | 0.615234 | 0.794678 | 0.894012 | 4.47619 | 1.47619 |
| SC00011 | 8 | 2x4 | 1 |   | abelian | 2 | 0.0 | 0.375 | 0.65625 | 0.820312 | 0.908203 | 0.953613 | 3.333333 | 1.333333 |
| SC00012 | 8 | 8 | 1 |   | C\_8 | 1 | 0.5 | 0.75 | 0.875 | 0.9375 | 0.96875 | 0.984375 | 2.0 | 1.0 |
| SC00013 | 9 | 3x3 | 1 |   | abelian | 2 | 0.0 | 0.592593 | 0.855967 | 0.951075 | 0.98359 | 0.994519 | 2.625 | 0.625 |
| SC00014 | 9 | 9 | 1 |   | C\_9 | 1 | 0.666667 | 0.888889 | 0.962963 | 0.987654 | 0.995885 | 0.998628 | 1.5 | 0.5 |
| SC00015 | 10 | 10 | 1 |   | C\_10 | 1 | 0.4 | 0.72 | 0.868 | 0.936 | 0.96844 | 0.984312 | 2.138889 | 1.138889 |
| SC00016 | 10 | 2 | 5 | 5: (1) | D\_5 | 2 | 0.0 | 0.6 | 0.84 | 0.93 | 0.9672 | 0.98406 | 2.694444 | 0.694444 |
| SC00017 | 11 | 11 | 1 |   | C\_11 | 1 | 0.909091 | 0.991736 | 0.999249 | 0.999932 | 0.999994 | 0.999999 | 1.1 | 0.1 |
| SC00018 | 12 | 12 | 1 |   | C\_12 | 1 | 0.333333 | 0.666667 | 0.842593 | 0.925926 | 0.964763 | 0.983025 | 2.3 | 1.3 |
| SC00019 | 12 | 2x2 | 3 | 3: (0,1) | D\_6 | 2 | 0.0 | 0.25 | 0.583333 | 0.789931 | 0.896991 | 0.949689 | 3.578788 | 1.578788 |
| SC00020 | 12 | 2x6 | 1 |   | abelian | 2 | 0.0 | 0.333333 | 0.631944 | 0.810185 | 0.904466 | 0.952305 | 3.415152 | 1.415152 |
| SC00021 | 12 | 4 | 3 | 3: (2) |   | 2 | 0.0 | 0.5 | 0.777778 | 0.902778 | 0.95679 | 0.980324 | 2.9 | 0.9 |
| SC00022 | 13 | 13 | 1 |   | C\_13 | 1 | 0.923077 | 0.994083 | 0.999545 | 0.999965 | 0.999997 | 1.0 | 1.083333 | 0.083333 |
| SC00023 | 14 | 14 | 1 |   | C\_14 | 1 | 0.428571 | 0.734694 | 0.872449 | 0.93711 | 0.968692 | 0.984367 | 2.089744 | 1.089744 |
| SC00024 | 14 | 2 | 7 | 7: (1) | D\_7 | 2 | 0.0 | 0.642857 | 0.857143 | 0.934767 | 0.968347 | 0.984316 | 2.628205 | 0.628205 |
| SC00025 | 15 | 15 | 1 |   | C\_15 | 1 | 0.533333 | 0.853333 | 0.955259 | 0.986074 | 0.995566 | 0.998564 | 1.678571 | 0.678571 |
| SC00026 | 16 | 16 | 1 |   | C\_16 | 1 | 0.5 | 0.75 | 0.875 | 0.9375 | 0.96875 | 0.984375 | 2.0 | 1.0 |
| SC00027 | 16 | 2x2x2x2 | 1 |   | abelian | 4 | 0.0 | 0.0 | 0.0 | 0.307617 | 0.596008 | 0.782261 | 5.542857 | 1.542857 |
| SC00028 | 16 | 2x2x4 | 1 |   | abelian | 3 | 0.0 | 0.0 | 0.328125 | 0.615234 | 0.794678 | 0.894012 | 4.47619 | 1.47619 |
| SC00029 | 16 | 2x8 | 1 |   | abelian | 2 | 0.0 | 0.375 | 0.65625 | 0.820312 | 0.908203 | 0.953613 | 3.333333 | 1.333333 |
| SC00030 | 16 | 4x4 | 1 |   | abelian | 2 | 0.0 | 0.375 | 0.65625 | 0.820312 | 0.908203 | 0.953613 | 3.333333 | 1.333333 |
| SC00031 | 17 | 17 | 1 |   | C\_17 | 1 | 0.941176 | 0.99654 | 0.999796 | 0.999988 | 0.999999 | 1.0 | 1.0625 | 0.0625 |
| SC00032 | 18 | 18 | 1 |   | C\_18 | 1 | 0.333333 | 0.666667 | 0.842593 | 0.925926 | 0.964763 | 0.983025 | 2.3 | 1.3 |
| SC00033 | 18 | 3x6 | 1 |   | abelian | 2 | 0.0 | 0.444444 | 0.748971 | 0.891632 | 0.952853 | 0.978979 | 3.001471 | 1.001471 |
| SC00034 | 18 | 6 | 3 | 3: (3) |   | 2 | 0.0 | 0.444444 | 0.748971 | 0.891632 | 0.952853 | 0.978979 | 3.001471 | 1.001471 |
| SC00035 | 18 | 2 | 3^2 | 3: (1)^2 |   | 3 | 0.0 | 0.0 | 0.518519 | 0.802469 | 0.921353 | 0.968221 | 3.813235 | 0.813235 |
| SC00036 | 19 | 19 | 1 |   | C\_19 | 1 | 0.947368 | 0.99723 | 0.999854 | 0.999992 | 1.0 | 1.0 | 1.055556 | 0.055556 |
| SC00037 | 20 | 20 | 1 |   | C\_20 | 1 | 0.4 | 0.72 | 0.868 | 0.936 | 0.96844 | 0.984312 | 2.138889 | 1.138889 |
| SC00038 | 20 | 2x10 | 1 |   | abelian | 2 | 0.0 | 0.36 | 0.651 | 0.819 | 0.907913 | 0.953552 | 3.355263 | 1.355263 |
| SC00039 | 20 | 2x2 | 5 | 5: (0,1) | D\_10 | 2 | 0.0 | 0.3 | 0.63 | 0.81375 | 0.90675 | 0.953308 | 3.442982 | 1.442982 |
| SC00040 | 20 | 4 | 5 | 5: (1) |   | 2 | 0.0 | 0.6 | 0.84 | 0.93 | 0.9672 | 0.98406 | 2.694444 | 0.694444 |
| SC00041 | 20 | 4 | 5 | 5: (2) |   | 2 | 0.0 | 0.6 | 0.84 | 0.93 | 0.9672 | 0.98406 | 2.694444 | 0.694444 |
| SC00042 | 21 | 21 | 1 |   | C\_21 | 1 | 0.571429 | 0.870748 | 0.960155 | 0.987243 | 0.995826 | 0.99862 | 1.616667 | 0.616667 |
| SC00043 | 21 | 3 | 7 | 7: (1) |   | 2 | 0.0 | 0.761905 | 0.943311 | 0.984775 | 0.99547 | 0.998569 | 2.316667 | 0.316667 |
| SC00044 | 22 | 22 | 1 |   | C\_22 | 1 | 0.454545 | 0.743802 | 0.874343 | 0.937436 | 0.968744 | 0.984374 | 2.052381 | 1.052381 |
| SC00045 | 22 | 2 | 11 | 11: (1) | D\_11 | 2 | 0.0 | 0.681818 | 0.867769 | 0.936796 | 0.968684 | 0.984369 | 2.57619 | 0.57619 |
| SC00046 | 23 | 23 | 1 |   | C\_23 | 1 | 0.956522 | 0.99811 | 0.999918 | 0.999996 | 1.0 | 1.0 | 1.045455 | 0.045455 |
| SC00047 | 24 | 24 | 1 |   | C\_24 | 1 | 0.333333 | 0.666667 | 0.842593 | 0.925926 | 0.964763 | 0.983025 | 2.3 | 1.3 |
| SC00048 | 24 | 2x12 | 1 |   | abelian | 2 | 0.0 | 0.333333 | 0.631944 | 0.810185 | 0.904466 | 0.952305 | 3.415152 | 1.415152 |
| SC00049 | 24 | 2x2x2 | 3 | 3: (0,0,1) |   | 3 | 0.0 | 0.0 | 0.291667 | 0.592448 | 0.784867 | 0.890333 | 4.550894 | 1.550894 |
| SC00050 | 24 | 2x2x6 | 1 |   | abelian | 3 | 0.0 | 0.0 | 0.315972 | 0.607639 | 0.791407 | 0.892786 | 4.501092 | 1.501092 |
| SC00051 | 24 | 2x4 | 3 | 3: (0,2) |   | 2 | 0.0 | 0.25 | 0.583333 | 0.789931 | 0.896991 | 0.949689 | 3.578788 | 1.578788 |
| SC00052 | 24 | 2x4 | 3 | 3: (1,0) |   | 2 | 0.0 | 0.25 | 0.583333 | 0.789931 | 0.896991 | 0.949689 | 3.578788 | 1.578788 |
| SC00053 | 24 | 8 | 3 | 3: (4) |   | 2 | 0.0 | 0.5 | 0.777778 | 0.902778 | 0.95679 | 0.980324 | 2.9 | 0.9 |
| SC00054 | 25 | 25 | 1 |   | C\_25 | 1 | 0.8 | 0.96 | 0.992 | 0.9984 | 0.99968 | 0.999936 | 1.25 | 0.25 |
| SC00055 | 25 | 5x5 | 1 |   | abelian | 2 | 0.0 | 0.768 | 0.95232 | 0.990413 | 0.998081 | 0.999616 | 2.291667 | 0.291667 |
| SC00056 | 26 | 26 | 1 |   | C\_26 | 1 | 0.461538 | 0.745562 | 0.874602 | 0.937467 | 0.968747 | 0.984375 | 2.043333 | 1.043333 |
| SC00057 | 26 | 2 | 13 | 13: (1) | D\_13 | 2 | 0.0 | 0.692308 | 0.869822 | 0.937073 | 0.968716 | 0.984372 | 2.563333 | 0.563333 |
| SC00058 | 27 | 27 | 1 |   | C\_27 | 1 | 0.666667 | 0.888889 | 0.962963 | 0.987654 | 0.995885 | 0.998628 | 1.5 | 0.5 |
| SC00059 | 27 | 3x3x3 | 1 |   | abelian | 3 | 0.0 | 0.0 | 0.570645 | 0.8454 | 0.947161 | 0.982241 | 3.663462 | 0.663462 |

… (7,736 more rows in the original file)

## constants\_v7.xlsx

[Open the file](inputs/constants_v7.xlsx) · Excel workbook, 16 KB

**Sheet: Nilpotent**

| Theorem 3.2: terms 1 - P(d+u) of sigma\_d |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| base term d+1 counts k = 0..d |   |   |   |   |   |   |   |
| u | d=1 | d=2 | d=3 | d=4 | d=5 | d=6 | d=inf |
| base - d | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 1 | 0.3921 | 0.4943 | 0.5327 | 0.5494 | 0.5571 | 0.5607 | 0.5642 |
| 2 | 0.1681 | 0.2314 | 0.2587 | 0.2714 | 0.2774 | 0.2803 | 0.2832 |
| 3 | 0.0761 | 0.109 | 0.1242 | 0.1314 | 0.1349 | 0.1367 | 0.1384 |
| 4 | 0.0356 | 0.0521 | 0.0599 | 0.0637 | 0.0656 | 0.0665 | 0.0674 |
| 5 | 0.017 | 0.0252 | 0.0291 | 0.0311 | 0.0321 | 0.0325 | 0.033 |
| 6 | 0.0083 | 0.0123 | 0.0143 | 0.0153 | 0.0158 | 0.016 | 0.0162 |
| 7 | 0.0041 | 0.0061 | 0.007 | 0.0075 | 0.0078 | 0.0079 | 0.008 |
| 8 | 0.002 | 0.003 | 0.0035 | 0.0037 | 0.0039 | 0.0039 | 0.004 |
| 9 | 0.001 | 0.0015 | 0.0017 | 0.0019 | 0.0019 | 0.0019 | 0.002 |
| 10 | 0.0005 | 0.0007 | 0.0009 | 0.0009 | 0.001 | 0.001 | 0.001 |
| 11 | 0.0002 | 0.0004 | 0.0004 | 0.0005 | 0.0005 | 0.0005 | 0.0005 |
| 12 | 0.0001 | 0.0002 | 0.0002 | 0.0002 | 0.0002 | 0.0002 | 0.0002 |
| 13 | 0.0001 | 0.0001 | 0.0001 | 0.0001 | 0.0001 | 0.0001 | 0.0001 |
| 14 | 0 | 0 | 0.0001 | 0.0001 | 0.0001 | 0.0001 | 0.0001 |
| 15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 17 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 18 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 19 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 21 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 23 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 24 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 25 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 26 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 27 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 28 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 29 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 31 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 33 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 34 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 35 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 37 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 38 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 39 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 40 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 41 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 42 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 43 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 44 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 45 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| sum = sigma\_d - d | 1.7052 | 1.9362 | 2.0329 | 2.0772 | 2.0983 | 2.1085 | 2.1185 |

**Sheet: Dihedral**

| Theorem 4.2: terms of delta |   |   |   |
|---|---|---|---|
| k = 0, 1, 2 contribute 3 |   |   |   |
| k | 1-2^-k | prod p&gt;2 (1-p^(1-k)) | term |
| 0..2 |   |   | 3 |
| 3 | 0.875 | 0.8106 | 0.2908 |
| 4 | 0.9375 | 0.9508 | 0.1087 |
| 5 | 0.9688 | 0.9855 | 0.0453 |
| 6 | 0.9844 | 0.9955 | 0.0201 |
| 7 | 0.9922 | 0.9986 | 0.0092 |
| 8 | 0.9961 | 0.9995 | 0.0044 |
| 9 | 0.998 | 0.9998 | 0.0021 |
| 10 | 0.999 | 0.9999 | 0.001 |
| 11 | 0.9995 | 1 | 0.0005 |
| 12 | 0.9998 | 1 | 0.0002 |
| 13 | 0.9999 | 1 | 0.0001 |
| 14 | 0.9999 | 1 | 0.0001 |
| 15 | 1 | 1 | 0 |
| 16 | 1 | 1 | 0 |
| 17 | 1 | 1 | 0 |
| 18 | 1 | 1 | 0 |
| 19 | 1 | 1 | 0 |
| 20 | 1 | 1 | 0 |
| 21 | 1 | 1 | 0 |
| 22 | 1 | 1 | 0 |
| 23 | 1 | 1 | 0 |
| 24 | 1 | 1 | 0 |
| 25 | 1 | 1 | 0 |
| 26 | 1 | 1 | 0 |
| 27 | 1 | 1 | 0 |
| 28 | 1 | 1 | 0 |
| 29 | 1 | 1 | 0 |
| 30 | 1 | 1 | 0 |
| 31 | 1 | 1 | 0 |
| 32 | 1 | 1 | 0 |
| 33 | 1 | 1 | 0 |
| 34 | 1 | 1 | 0 |
| 35 | 1 | 1 | 0 |
| 36 | 1 | 1 | 0 |
| 37 | 1 | 1 | 0 |
| 38 | 1 | 1 | 0 |
| 39 | 1 | 1 | 0 |
| 40 | 1 | 1 | 0 |
| 41 | 1 | 1 | 0 |
| 42 | 1 | 1 | 0 |
| 43 | 1 | 1 | 0 |
| 44 | 1 | 1 | 0 |
| 45 | 1 | 1 | 0 |
| 46 | 1 | 1 | 0 |
| 47 | 1 | 1 | 0 |
| delta |   |   | 3.4825 |

**Sheet: Supersoluble**

| Conjecture 5.1: terms 1 - (product in step 4 of the outline), k = d+u |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| base term d+2 counts k = 0..d+1 |   |   |   |   |   |   |
| u | d=2 | d=3 | d=4 | d=5 | d=6 | d=inf (kappa) |
| base - d | 2 | 2 | 2 | 2 | 2 | 2 |
| 2 | 0.307 | 0.3455 | 0.3601 | 0.3665 | 0.3693 | 0.372 |
| 3 | 0.1274 | 0.1469 | 0.1554 | 0.1592 | 0.161 | 0.1628 |
| 4 | 0.0572 | 0.0666 | 0.0708 | 0.0728 | 0.0738 | 0.0747 |
| 5 | 0.0268 | 0.0312 | 0.0333 | 0.0343 | 0.0348 | 0.0353 |
| 6 | 0.0128 | 0.0149 | 0.016 | 0.0165 | 0.0167 | 0.017 |
| 7 | 0.0062 | 0.0073 | 0.0078 | 0.008 | 0.0081 | 0.0083 |
| 8 | 0.003 | 0.0036 | 0.0038 | 0.0039 | 0.004 | 0.0041 |
| 9 | 0.0015 | 0.0018 | 0.0019 | 0.0019 | 0.002 | 0.002 |
| 10 | 0.0007 | 0.0009 | 0.0009 | 0.001 | 0.001 | 0.001 |
| 11 | 0.0004 | 0.0004 | 0.0005 | 0.0005 | 0.0005 | 0.0005 |
| 12 | 0.0002 | 0.0002 | 0.0002 | 0.0002 | 0.0002 | 0.0002 |
| 13 | 0.0001 | 0.0001 | 0.0001 | 0.0001 | 0.0001 | 0.0001 |
| 14 | 0 | 0.0001 | 0.0001 | 0.0001 | 0.0001 | 0.0001 |
| 15 | 0 | 0 | 0 | 0 | 0 | 0 |
| 16 | 0 | 0 | 0 | 0 | 0 | 0 |
| 17 | 0 | 0 | 0 | 0 | 0 | 0 |
| 18 | 0 | 0 | 0 | 0 | 0 | 0 |
| 19 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20 | 0 | 0 | 0 | 0 | 0 | 0 |
| 21 | 0 | 0 | 0 | 0 | 0 | 0 |
| 22 | 0 | 0 | 0 | 0 | 0 | 0 |
| 23 | 0 | 0 | 0 | 0 | 0 | 0 |
| 24 | 0 | 0 | 0 | 0 | 0 | 0 |
| sum = bound - d | 2.5434 | 2.6194 | 2.6509 | 2.6651 | 2.6718 | 2.678 |
| primes to 3x10^7 (1857859 primes); tail from the prime zeta function P(s), s = 2..6; terms past u = 24 are below 1e-7 |   |   |   |   |   |   |

## cunningham\_comments\_v7.docx

[Open the file](inputs/cunningham_comments_v7.docx) · Word document, 11 KB

**Comments on “Random generation of nilpotent, dihedral and supersoluble groups”, version 7**

Tiffany Cunningham, 8 June 2026

Peggy, I have read all of it. It reads well. Seven comments, in the order I met them.

1.  *Abstract.* The nilpotent constant is the cleanest thing in the paper. I would open the abstract with it and say plainly that it is new. At present the word is buried in the second sentence.

2.  *Theorem 3.2, statement.* You give σ = 2.118456… and then state the bound as *e*(*G*) \< *d*(*G*) + 2.118456. That is a truncated decimal. If groups get arbitrarily close to *d* + σ, the statement with the truncated number is false. State the bound with σ, or round up.

3.  *Theorem 3.2, proof of the second part.* “Hence *e*(*G_(x)*) tends to σ*_(d)*” takes a limit inside an infinite sum over *k*. I am sure it is all right but the reason should be given. The same step is used in Theorem 4.2 and I suppose it will be used in Section 5.

4.  *Theorem 4.1.* I do not think this is right when \|*A*\| is even. When *n* is even the reflections in *D_(n)* fall into two conjugacy classes, so “the first reflection” is not a harmless choice: the answer could depend on which class it lies in. I tried *D*₄, got confused between the two classes, and gave up. I suggest you assume \|*A*\| odd in Theorems 4.1 and 4.2, and say “odd *n*” in the abstract. You lose very little.

5.  *Section 2.* An example that is not nilpotent would help. For *S*₃ I get *e*(*S*₃) = 29/10 by hand from Lemma 2.2. Please check it and use it if you agree.

6.  *Corollary 5.2.* Why *d*(*G*) + 2 and not *d*(*G*) + 1? For nilpotent groups *d*(*G*) + 1 is enough, by the proof of Theorem 3.2. If *d*(*G*) + 2 is the truth for supersoluble groups the paper ought to show that *d*(*G*) + 1 fails.

7.  *Section 5 generally.* If the proof does not come in time I would have no objection to leaving this as a conjecture, with the census as support. Seven thousand groups without an exception is respectable evidence.

T.C.

## estancia\_annual\_report\_text.eml

[Open the file](inputs/estancia_annual_report_text.eml) · email, 1 KB

```
From: Sara King <sking@estanciafund.org>
To: Peggy Le <peggy@manzanoalgebra.com>
Date: Fri, 12 Jun 2026 11:05:00 -0600
Subject: EF-2024-017: text for the annual report

Dear Peggy,

The annual report goes to the printer on July 6, and I'd like to have your award in it. This is what I have written from your January progress letter:

   "Manzano Algebra, a seven-person company in Albuquerque, set out to learn how many elements must be picked at random from a finite group before they generate it. The team discovered a new constant, 2.118456, which governs the nilpotent groups, and found the exact answer for the dihedral groups. They went on to prove that the far larger family of supersoluble groups behaves in the same way: however complicated the group, fewer than three extra picks are enough on average."

Please correct anything that isn't right. Our board members are not mathematicians, so it needs to stay at about this length and level. I need it back with the final paper on June 30.

With thanks,

Sara King
Program Officer
Estancia Fund for Basic Mathematics
```

## igor\_section5\_outline.pdf

[Open the file](inputs/igor_section5_outline.pdf) · PDF, 44 KB

```
Supersoluble case: outline for Section 5
Igor Lane, working notes, 12 March 2026, last touched 21 May 2026
Aim. Conjecture 5.1: 𝑒(𝐺) < 𝑑(𝐺) + 𝜅 for supersoluble 𝐺, same shape as Theorem 3.2. Write
𝑑= 𝑑(𝐺) throughout, 𝑑≥2 (if 𝑑= 1 the group is cyclic and Section 3 covers it).
Step 1. Reduce to chief factors. Lemma 2.2. Only complemented factors matter. Each has prime or‐
der 𝑝.
Step 2. How often can one type occur? Straight from Lemma 2.3. A central type occurs at most 𝑑
times. A non-central type occurs at most 𝑑−1 times, because of the 𝜃𝑖= 1.
Step 3. How many types are there at a given 𝑝? A chief factor of order 𝑝 is a one-dimensional
module over 𝔽𝑝. An element of 𝐺 can only act on it by multiplying by a scalar 𝜆∈𝔽𝑝×, and there are
𝑝−1 scalars. 𝜆= 1 is the central type. So there is one central type and there are at most 𝑝−2 non-
central types. For 𝑝= 2 there is only the central one, as there should be.
Step 4. Put it together. For 𝑘= 𝑑+ 𝑢,
𝑃𝐺(𝑘) ≥∏
𝑝
𝑑−1
∏
𝑖= 0
(1 −𝑝𝑖−𝑘) ⋅
[ 𝑑−1
∏
𝑗= 1
(1 −𝑝𝑗−𝑘)
]𝑝−2
≥∏
𝑝
∏
𝑡≥𝑢+ 1
(1 −𝑝−𝑡)
𝑝−1.
The leading term at 𝑝 is about 𝑝⋅𝑝−(𝑢+ 1) = 𝑝−𝑢, so the product is positive as soon as 𝑢≥2 and it is
zero at 𝑢= 1. That is the one extra draw compared with the nilpotent case. The terms of 𝑒(𝐺) with
𝑘≤𝑑+ 1 give at most 𝑑+ 2.
Step 5. The constant. Sum over 𝑢≥2:
𝜅= 2 + ∑
𝑢≥2
(1 −∏
𝑝
∏
𝑡≥𝑢+ 1
(1 −𝑝−𝑡)
𝑝−1) = 2.678046…
Lucas has run it with primes to 3 × 107 and a tail correction. Values for fixed 𝑑 are on his third sheet.
Step 6. Best possible? Need one family of groups with every type present at every 𝑝≤𝑥, each as of‐
ten as Step 2 allows. Should be 𝑉⋊𝐻 with 𝐻= 𝐶𝑚
𝑑, where 𝑚 is a common multiple of the numbers
𝑝 and 𝑝−1 for 𝑝≤𝑥, and 𝑉 the sum of all the non-central types, each taken 𝑑−1 times. Have not
written this down.
Sanity check. Largest excess in the census is 2.101 (SC07541). Well inside 2.678. At 𝑑= 3 it is
1.974, at 𝑑= 4 it is 1.833, at 𝑑= 5 it is 1.674.
To do
write Steps 3 and 4 out properly
Step 6: check 𝑑(𝐺) = 𝑑 for that family
limits: products go to what they should as 𝑥→∞, and the sum over 𝑘 goes along with them
strict inequality
I. Lane, notes   1
```

## random\_generation\_v7.pdf

[Open the file](inputs/random_generation_v7.pdf) · PDF, 91 KB

```
--- page 1 of 5 ---
Random generation of nilpotent, dihedral and supersoluble
groups
Igor Lane, Lucas Huang and Peggy Le
Manzano Algebra, LLC, Albuquerque, New Mexico
Version 7, 29 May 2026. Not for circulation. Award EF-2024-017.
Abstract. Let 𝑒(𝐺) be the expected number of elements that have to be drawn from a finite group 𝐺,
uniformly at random and with replacement, before the elements drawn generate 𝐺, and let 𝑑(𝐺) be
the least number of elements that generate 𝐺. We prove that 𝑒(𝐺) < 𝑑(𝐺) + 2.118456 for every fi‐
nite nilpotent group 𝐺, and that this new constant is best possible. We find 𝑒(𝐺) exactly for general‐
ized dihedral groups and show that 𝑒(𝐷𝑛) < 3.482504 for every dihedral group, again with the best
possible constant. We conjecture that the nilpotent result extends to supersoluble groups with the
constant 2.678046 in place of 2.118456.
1. Introduction
Draw elements 𝑥1, 𝑥2, … independently and uniformly from a finite group 𝐺, with replacement, and
stop as soon as the elements drawn generate 𝐺. Write 𝑒(𝐺) for the expected number of draws.
Plainly 𝑒(𝐺) ≥𝑑(𝐺), where 𝑑(𝐺) is the minimal number of generators, and we call 𝑒(𝐺) −𝑑(𝐺)
the excess of 𝐺. The question in this paper is how large the excess can be when 𝐺 runs through a
given class of groups.
Some restriction on the class is needed. Kantor and Lubotzky [4] observed that the direct product of
𝑛!/8 copies of the alternating group 𝐴𝑛 can be generated by two elements when 𝑛 is large, while for
any fixed 𝑘 the probability that 𝑘 random elements generate it tends to 0 as 𝑛→∞. Over all finite
groups, then, the excess is unbounded even when 𝑑(𝐺) = 2. Lubotzky [5] gives a bound for all 𝐺 in
terms of 𝑑(𝐺) and log log |𝐺|.
At the other end are the nilpotent groups. Section 3 shows that their excess is less than 2.118456,
whatever the order of the group and whatever the number of generators. We believe that this constant
is new. Section 4 treats the generalized dihedral groups, which are the simplest supersoluble groups
that need not be nilpotent. Section 5 turns to supersoluble groups in general. There we expect the
same behaviour as in the nilpotent case, the loss of nilpotency costing about half of one further draw,
and we state this as Conjecture 5.1.
Table 1 collects the constants.
Table 1. Supremum of 𝑒(𝐺) −𝑑(𝐺) over each class.
Class
Supremum
Attained?
Reference
Finite cyclic groups
1.705211
no
Table 2, 𝑑= 1
Finite nilpotent groups
2.118456
no
Theorem 3.2
Dihedral groups 𝐷𝑛, 𝑛≥3
1.482504
no
Theorem 4.2
Finite supersoluble groups
2.678046
no
Conjecture 5.1
Random generation, v7   1

--- page 2 of 5 ---
2. Notation and preliminaries
All groups are finite. 𝐷𝑛 is the dihedral group of order 2𝑛, 𝐶𝑛 is the cyclic group of order 𝑛, 𝛷(𝐺) is
the Frattini subgroup and 𝐺′ the derived subgroup. The letter 𝑝 always stands for a prime, and a
product or sum over 𝑝 with no other condition is over all primes. 𝑃𝐺(𝑘) is the probability that 𝑘 ele‐
ments of 𝐺, drawn independently and uniformly with replacement, generate 𝐺; we set 𝑃𝐺(0) = 1 if
𝐺= 1 and 𝑃𝐺(0) = 0 otherwise. Since more than 𝑘 draws are needed exactly when the first 𝑘 do not
generate,
𝑒(𝐺) = ∑
𝑘≥0
(1 −𝑃𝐺(𝑘)).
(1)
Lemma 2.1. Let 𝑁 be a normal subgroup of 𝐺. Then 𝑃𝐺(𝑘) ≤𝑃𝐺/𝑁(𝑘) for all 𝑘, so 𝑒(𝐺) ≥𝑒(𝐺/𝑁).
If 𝑁≤𝛷(𝐺) then equality holds throughout, and 𝑑(𝐺) = 𝑑(𝐺/𝑁).
Proof. If 𝑥1, …, 𝑥𝑘 generate 𝐺 then their images generate 𝐺/𝑁, and the images of independent uni‐
form elements of 𝐺 are independent and uniform in 𝐺/𝑁. If 𝑁≤𝛷(𝐺) and the images generate 𝐺/𝑁,
then ⟨𝑥1, …, 𝑥𝑘⟩𝑁= 𝐺, and so ⟨𝑥1, …, 𝑥𝑘⟩= 𝐺. ▫
A chief factor 𝐻/𝐾 of 𝐺 is complemented if it has a complement in 𝐺/𝐾. In a soluble group a chief
factor is either complemented or contained in 𝛷(𝐺/𝐾). In a supersoluble group every chief factor has
prime order.
Lemma 2.2 (Gaschütz [2]). Let 𝐺 be a finite supersoluble group and fix a chief series of 𝐺. Let
𝐴1, …, 𝐴𝑟 represent the 𝐺-isomorphism classes of the complemented factors in the series. Let
𝑝𝑖= |𝐴𝑖|, let 𝑚𝑖 be the number of complemented factors in the series that are 𝐺-isomorphic to 𝐴𝑖,
and let 𝜃𝑖= 0 if 𝐴𝑖 is central and 𝜃𝑖= 1 if it is not. Then for all 𝑘≥0
𝑃𝐺(𝑘) =
𝑟
∏
𝑖= 1
𝑚𝑖−1
∏
𝑗= 0
(1 −𝑝𝑖
𝜃𝑖+ 𝑗−𝑘).
(2)
The numbers 𝑟, 𝑝𝑖, 𝑚𝑖, 𝜃𝑖 do not depend on the series chosen.
This is the supersoluble case of Gaschütz’s formula for the Eulerian function of a finite soluble
group; the function itself goes back to Hall [3].
Lemma 2.3. In the notation of Lemma 2.2, 𝑑(𝐺) = max𝑖(𝑚𝑖+ 𝜃𝑖) for every finite supersoluble
group 𝐺≠1.
Proof. 𝑑(𝐺) is the least 𝑘 with 𝑃𝐺(𝑘) > 0. For 𝑘≥max𝑖(𝑚𝑖+ 𝜃𝑖) every exponent in (2) is negative,
so every factor is positive. Let 1 ≤𝑘< 𝑚𝑖+ 𝜃𝑖 for some 𝑖. Then 𝑗= 𝑘−𝜃𝑖 satisfies 0 ≤𝑗≤𝑚𝑖−1,
and the corresponding factor is 0. ▫
Example 2.4. Let 𝐺= 𝐶6. There are two complemented factors, both central, of orders 2 and 3, and
𝑃𝐺(𝑘) = (1 −2−𝑘)(1 −3−𝑘). Summing (1) as geometric series gives 𝑒(𝐶6) = 1 + 1 + 1
2 −1
5 = 23
10.
3. Nilpotent groups
Theorem 3.1. Let 𝐺 be a finite nilpotent group, and for each prime 𝑝 let 𝑑𝑝 be the minimal number
of generators of the Sylow 𝑝-subgroup of 𝐺. Then
Random generation, v7   2

--- page 3 of 5 ---
𝑃𝐺(𝑘) = ∏
𝑝
𝑑𝑝−1
∏
𝑖= 0
(1 −𝑝𝑖−𝑘),
𝑑(𝐺) = max
𝑝
𝑑𝑝.
Proof. By Lemma 2.1 we may replace 𝐺 by 𝐺/𝛷(𝐺), which is the direct product of the elementary
abelian groups 𝐶𝑝
𝑑𝑝. Elements generate a direct product of groups of coprime orders exactly when
their components generate every factor, so 𝑃𝐺(𝑘) is the product over 𝑝 of the probability that 𝑘 ran‐
dom vectors span 𝔽𝑝
𝑑𝑝. This is the probability that a random 𝑑𝑝× 𝑘 matrix over 𝔽𝑝 has linearly inde‐
pendent rows, which is ∏𝑖= 0
𝑑𝑝−1 (1 −𝑝𝑖−𝑘). ▫
Theorem 3.2. Let
𝜎= 1 + ∑
𝑢≥1
(
1 −
∏
𝑗≥𝑢+ 1
𝜁(𝑗)
−1)
= 2.118456…
Then 𝑒(𝐺) < 𝑑(𝐺) + 2.118456 for every finite nilpotent group 𝐺, and the constant cannot be re‐
placed by a smaller one.
Proof. Let 𝑑= 𝑑(𝐺) ≥1. Since 𝑑𝑝≤𝑑 for every 𝑝, Theorem 3.1 gives, for 𝑘≥𝑑+ 1,
𝑃𝐺(𝑘) ≥∏
𝑝
𝑑−1
∏
𝑖= 0
(1 −𝑝𝑖−𝑘) =
𝑘
∏
𝑗= 𝑘−𝑑+ 1
𝜁(𝑗)
−1 >
∏
𝑗≥𝑘−𝑑+ 1
𝜁(𝑗)
−1.
For 𝑘≤𝑑 we use only 1 −𝑃𝐺(𝑘) ≤1, which accounts for 𝑑+ 1 terms of (1). Writing 𝑘= 𝑑+ 𝑢 in the
remaining terms gives 𝑒(𝐺) < 𝑑+ 𝜎.
For the second statement let 𝑥≥2, let 𝑚 be the product of the primes 𝑝≤𝑥, and let 𝐺𝑥= 𝐶𝑚
𝑑. Then
𝑑(𝐺𝑥) = 𝑑, and 𝑃𝐺𝑥(𝑘) = ∏𝑝≤𝑥∏𝑖= 0
𝑑−1 (1 −𝑝𝑖−𝑘). As 𝑥→∞ this tends to 0 for 𝑘≤𝑑, because
∑𝑝1/𝑝 diverges, and to ∏𝑗= 𝑘−𝑑+ 1
𝑘
𝜁(𝑗)
−1 for 𝑘≥𝑑+ 1. Hence 𝑒(𝐺𝑥) tends to
𝜎𝑑= 𝑑+ 1 +
∑
𝑘≥𝑑+ 1
(
1 −
𝑘
∏
𝑗= 𝑘−𝑑+ 1
𝜁(𝑗)
−1)
,
and 𝜎𝑑−𝑑→𝜎 as 𝑑→∞. ▫
The numbers 𝜎𝑑 are the best possible bounds for fixed 𝑑. Table 2 gives the first few.
Table 2. Supremum 𝜎𝑑 of 𝑒(𝐺) over finite nilpotent groups 𝐺 with 𝑑(𝐺) = 𝑑.
𝑑
𝜎𝑑
𝜎𝑑−𝑑
1
2.705211
1.705211
2
3.936158
1.936158
3
5.032946
2.032946
4
6.077199
2.077199
5
7.098256
2.098256
6
8.108484
2.108484
Random generation, v7   3

--- page 4 of 5 ---
4. Generalized dihedral groups
For an abelian group 𝐴 let Dih(𝐴) = 𝐴⋊⟨𝑠⟩, where 𝑠2 = 1 and 𝑠𝑎𝑠−1 = 𝑎−1 for all 𝑎∈𝐴. Thus
Dih(𝐶𝑛) = 𝐷𝑛. The elements of 𝐴 are called rotations and those of the coset 𝐴𝑠 reflections.
Theorem 4.1. Let 𝐴 be a finite abelian group. Then for all 𝑘≥1
𝑃Dih(𝐴)(𝑘) = (1 −2−𝑘) 𝑃𝐴(𝑘−1).
Proof. Let 𝑥1, …, 𝑥𝑘 be random elements of Dih(𝐴). They cannot generate unless at least one of
them is a reflection, and this happens with probability 1 −2−𝑘. Suppose that it does, and let 𝑥𝑖= 𝑎𝑠
be the first reflection among them. For 𝑗≠𝑖 put 𝑦𝑗= 𝑥𝑗 if 𝑥𝑗 is a rotation and 𝑦𝑗= 𝑥𝑗𝑥𝑖−1 if it is a re‐
flection. Every 𝑦𝑗 is in 𝐴, and ⟨𝑥1, …, 𝑥𝑘⟩= ⟨𝑥𝑖, 𝑦𝑗(𝑗≠𝑖)⟩. As 𝑥𝑖 has order 2 and inverts 𝐴, it nor‐
malizes every subgroup of 𝐴, so this group is 𝐵⟨𝑥𝑖⟩ with 𝐵= ⟨𝑦𝑗(𝑗≠𝑖)⟩, and it meets 𝐴 in 𝐵. It is
therefore the whole group exactly when 𝐵= 𝐴. Given the index 𝑖, given which of the 𝑥𝑗 are reflec‐
tions, and given 𝑥𝑖, the 𝑘−1 elements 𝑦𝑗 are independent and uniform on 𝐴. So the conditional prob‐
ability that 𝐵= 𝐴 is 𝑃𝐴(𝑘−1). ▫
In particular 𝑑(Dih(𝐴)) = 𝑑(𝐴) + 1. We turn to the dihedral groups themselves.
Theorem 4.2. Let
𝛿= 3 + ∑
𝑘≥3
(
1 −(1 −2−𝑘) ∏
𝑝> 2
(1 −𝑝1 −𝑘)
)
= 3.482504…
Then 𝑒(𝐷𝑛) < 𝛿 for every 𝑛≥3, and 𝛿 cannot be replaced by a smaller number.
Proof. By Theorem 4.1 and Theorem 3.1, 𝑃𝐷𝑛(𝑘) is the product of 1 −2−𝑘 and the factors 1 −𝑝1 −𝑘
for the primes 𝑝 that divide 𝑛. If 𝑛 is even then 2 divides 𝑛 as well, but the prime 2 has already been
accounted for by the factor 1 −2−𝑘. So in every case
𝑃𝐷𝑛(𝑘) ≥(1 −2−𝑘) ∏
𝑝> 2
(1 −𝑝1 −𝑘)
(𝑘≥3),
with strict inequality because only finitely many primes divide 𝑛. The terms of (1) with 𝑘≤2 con‐
tribute at most 3, and the bound follows. Taking 𝑛 to be the product of the odd primes up to 𝑥 and let‐
ting 𝑥→∞ shows that 𝛿 is best possible; the term 𝑘= 2 tends to 1 because ∏2 < 𝑝≤𝑥(1 −1/𝑝) →0. 
▫
Corollary 4.3. Let 𝐴≠1 be a finite abelian group. Then 𝑒(Dih(𝐴)) < 𝑒(𝐴) + 1 + 2−𝑑(𝐴).
Proof. By (1) and Theorem 4.1,
𝑒(Dih(𝐴)) = 1 + ∑
𝑗≥0
(1 −(1 −2−𝑗−1)𝑃𝐴(𝑗)) = 1 + 𝑒(𝐴) +
∑
𝑗≥𝑑(𝐴)
2−𝑗−1𝑃𝐴(𝑗),
because 𝑃𝐴(𝑗) = 0 for 𝑗< 𝑑(𝐴). Since 𝑃𝐴(𝑗) < 1, the last sum is less than ∑𝑗≥𝑑(𝐴) 2−𝑗−1 = 2−𝑑(𝐴)
. ▫
Remark 4.4. The largest excess we know of for any two-generator supersoluble group is 2.101074.
It belongs to a group of order 972 in the list described in Section 5. Acciaro [1] gives generation
probabilities for some other common families of groups.
Random generation, v7   4

--- page 5 of 5 ---
5. Supersoluble groups
Conjecture 5.1. Let
𝜅= 2 + ∑
𝑢≥2
(1 −∏
𝑝
∏
𝑡≥𝑢+ 1
(1 −𝑝−𝑡)
𝑝−1) = 2.678046…
Then 𝑒(𝐺) < 𝑑(𝐺) + 𝜅 for every finite supersoluble group 𝐺, and 𝜅 cannot be replaced by a smaller
number.
There are two grounds for the conjecture. The first is an outline of a proof, in which Lemma 2.2 is
combined with a count of the possible chief factors of order 𝑝; it is not yet complete. The second is
numerical. Lucas Huang has listed all groups of order at most 1000 of the form 𝑉⋊𝐻 with 𝐻 abelian
and 𝑉 a direct sum of non-trivial one-dimensional modules for 𝐻 (𝑉= 0 is allowed), 7795 groups in
all. The largest excess in the list is 2.101074, for a group of order 972 with 𝑑(𝐺) = 2, and the largest
excess for each fixed 𝑑(𝐺) falls as 𝑑(𝐺) goes from 2 to 6.
Corollary 5.2 (assuming the outline of Conjecture 5.1). There is a number 𝜀> 0 such that, for every
finite supersoluble group 𝐺, any 𝑑(𝐺) + 2 random elements of 𝐺 generate 𝐺 with probability at least
𝜀.
Remark 5.3. If Conjecture 5.1 holds, then supersoluble groups behave towards random generation as
nilpotent groups do: a bounded number of draws beyond 𝑑(𝐺) is enough on average, and the bound
does not depend on 𝐺 or on 𝑑(𝐺).
Acknowledgment
This work was supported by the Estancia Fund for Basic Mathematics under award EF-2024-017.
References
[1] V. Acciaro, The probability of generating some common families of finite groups, Utilitas Math.
49 (1996), 243–254.
[2] W. Gaschütz, Die Eulersche Funktion endlicher auflösbarer Gruppen, Illinois J. Math. 3 (1959),
469–476.
[3] P. Hall, The Eulerian functions of a group, Quart. J. Math. 7 (1936), 134–151.
[4] W. M. Kantor and A. Lubotzky, The probability of generating a finite classical group, Geom.
Dedicata 36 (1990), 67–87.
[5] A. Lubotzky, The expected number of random elements to generate a finite group, J. Algebra 257
(2002), 452–459.
Random generation, v7   5
```

## random\_generation\_v7.tex

[Open the file](inputs/random_generation_v7.tex) · LaTeX, 14 KB

```
% random_generation_v7.tex   I. Lane, L. Huang, P. Le
% 29 May 2026, version 7
\documentclass[11pt]{amsart}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{amsmath,amssymb,amsthm}
\usepackage{booktabs}
\newtheorem{theorem}{Theorem}[section]
\newtheorem{lemma}[theorem]{Lemma}
\newtheorem{corollary}[theorem]{Corollary}
\newtheorem{conjecture}[theorem]{Conjecture}
\theoremstyle{definition}
\newtheorem{example}[theorem]{Example}
\newtheorem{remark}[theorem]{Remark}
\title{Random generation of nilpotent, dihedral and supersoluble groups}
\author{Igor Lane}
\author{Lucas Huang}
\author{Peggy Le}
\address{Manzano Algebra, LLC, Albuquerque, New Mexico}
\date{Version 7, 29 May 2026}
\begin{document}
\begin{abstract}
Let $e(G)$ be the expected number of elements that have to be drawn
from a finite group $G$, uniformly at random and with replacement,
before the elements drawn generate $G$, and let $d(G)$ be the least
number of elements that generate $G$. We prove that
$e(G)<d(G)+2.118456$ for every finite nilpotent group $G$, and that
this new constant is best possible. We find $e(G)$ exactly for
generalized dihedral groups and show that $e(D_n)<3.482504$ for every
dihedral group, again with the best possible constant. We conjecture
that the nilpotent result extends to supersoluble groups with the
constant $2.678046$ in place of $2.118456$.
\end{abstract}
\maketitle

\section{Introduction}

Draw elements $x_1,x_2,\dots$ independently and uniformly from a
finite group $G$, with replacement, and stop as soon as the elements
drawn generate $G$. Write $e(G)$ for the expected number of draws.
Plainly $e(G)\ge d(G)$, where $d(G)$ is the minimal number of
generators, and we call $e(G)-d(G)$ the \emph{excess} of $G$. The
question in this paper is how large the excess can be when $G$ runs
through a given class of groups.

Some restriction on the class is needed. Kantor and Lubotzky \cite{KL}
observed that the direct product of $n!/8$ copies of the alternating
group $A_n$ can be generated by two elements when $n$ is large,
while for any fixed $k$ the probability that $k$ random elements
generate it tends to $0$ as $n\to\infty$. Over all finite groups,
then, the excess is unbounded even when $d(G)=2$. Lubotzky \cite{Lubotzky}
gives a bound for all $G$ in terms of $d(G)$ and $\log\log|G|$.

At the other end are the nilpotent groups. Section 3 shows that their
excess is less than $2.118456$, whatever the order of the group and
whatever the number of generators. We believe that this constant is new.
Section 4 treats the generalized dihedral groups, which are the simplest
supersoluble groups that need not be nilpotent. Section 5 turns to
supersoluble groups in general. There we expect the same behaviour as in
the nilpotent case, the loss of nilpotency costing about half of one
further draw, and we state this as Conjecture~\ref{conj:ss}.

Table~\ref{tab:1} collects the constants.

\begin{table}[ht]
\caption{Supremum of $e(G)-d(G)$ over each class.}\label{tab:1}
\begin{tabular}{llll}
\toprule
Class & Supremum & Attained? & Reference \\
\midrule
Finite cyclic groups & $1.705211$ & no & Table~\ref{tab:2}, $d=1$ \\
Finite nilpotent groups & $2.118456$ & no & Theorem~\ref{thm:nil} \\
Dihedral groups $D_n$, $n\ge 3$ & $1.482504$ & no & Theorem~\ref{thm:dih} \\
Finite supersoluble groups & $2.678046$ & no & Conjecture~\ref{conj:ss} \\
\bottomrule
\end{tabular}
\end{table}

\section{Notation and preliminaries}

All groups are finite. $D_n$ is the dihedral group of order $2n$,
$C_n$ is the cyclic group of order $n$, $\Phi(G)$ is the Frattini
subgroup and $G'$ the derived subgroup. The letter $p$ always stands
for a prime, and a product or sum over $p$ with no other condition is
over all primes. $P_G(k)$ is the probability that $k$ elements of
$G$, drawn independently and uniformly with replacement, generate
$G$; we set $P_G(0)=1$ if $G=1$ and $P_G(0)=0$ otherwise. Since
more than $k$ draws are needed exactly when the first $k$ do not
generate,
\begin{equation}\tag{1}
e(G)=\sum_{k\ge 0}\left(1-P_G(k)\right).
\end{equation}

\begin{lemma}\label{lem:quot}
Let $N$ be a normal subgroup of $G$. Then $P_G(k)\le P_{G/N}(k)$
for all $k$, so $e(G)\ge e(G/N)$. If $N\le\Phi(G)$ then equality
holds throughout, and $d(G)=d(G/N)$.
\end{lemma}

\begin{proof}
If $x_1,\dots,x_k$ generate $G$ then their images generate $G/N$,
and the images of independent uniform elements of $G$ are independent
and uniform in $G/N$. If $N\le\Phi(G)$ and the images generate
$G/N$, then $\langle x_1,\dots,x_k\rangle N=G$, and so
$\langle x_1,\dots,x_k\rangle=G$.
\end{proof}

A chief factor $H/K$ of $G$ is \emph{complemented} if it has a
complement in $G/K$. In a soluble group a chief factor is either
complemented or contained in $\Phi(G/K)$. In a supersoluble group
every chief factor has prime order.

\begin{lemma}[Gasch\"utz {\cite{Gaschutz}}]\label{lem:gasch}
Let $G$ be a finite supersoluble group and fix a chief series of
$G$. Let $A_1,\dots,A_r$ represent the $G$-isomorphism classes of
the complemented factors in the series. Let $p_i=|A_i|$, let $m_i$
be the number of complemented factors in the series that are
$G$-isomorphic to $A_i$, and let $\theta_i=0$ if $A_i$ is
central and $\theta_i=1$ if it is not. Then for all $k\ge 0$
\begin{equation}\tag{2}
P_G(k)=\prod_{i=1}^{r}\ \prod_{j=0}^{m_i-1}\left(1-p_i^{\,\theta_i+j-k}\right).
\end{equation}
The numbers $r$, $p_i$, $m_i$, $\theta_i$ do not depend on the
series chosen.
\end{lemma}

This is the supersoluble case of Gaschütz's formula for the Eulerian
function of a finite soluble group; the function itself goes back to
Hall \cite{Hall}.

\begin{lemma}\label{lem:d}
In the notation of Lemma~\ref{lem:gasch}, $d(G)=\max_i\,(m_i+\theta_i)$ for every
finite supersoluble group $G\ne 1$.
\end{lemma}

\begin{proof}
$d(G)$ is the least $k$ with $P_G(k)>0$. For
$k\ge\max_i(m_i+\theta_i)$ every exponent in (2) is negative, so every
factor is positive. Let $1\le k<m_i+\theta_i$ for some $i$. Then
$j=k-\theta_i$ satisfies $0\le j\le m_i-1$, and the corresponding
factor is $0$.
\end{proof}

\begin{example}\label{ex:c6}
Let $G=C_6$. There are two complemented factors, both central, of
orders $2$ and $3$, and $P_G(k)=(1-2^{-k})(1-3^{-k})$. Summing (1)
as geometric series gives
$e(C_6)=1+1+\tfrac12-\tfrac15=\tfrac{23}{10}$.
\end{example}

\section{Nilpotent groups}

\begin{theorem}\label{thm:nilP}
Let $G$ be a finite nilpotent group, and for each prime $p$ let
$d_p$ be the minimal number of generators of the Sylow $p$-subgroup
of $G$. Then
\[P_G(k)=\prod_{p}\ \prod_{i=0}^{d_p-1}\left(1-p^{\,i-k}\right),\qquad d(G)=\max_p d_p .\]
\end{theorem}

\begin{proof}
By Lemma~\ref{lem:quot} we may replace $G$ by $G/\Phi(G)$, which is the direct
product of the elementary abelian groups $C_p^{d_p}$. Elements
generate a direct product of groups of coprime orders exactly when their
components generate every factor, so $P_G(k)$ is the product over
$p$ of the probability that $k$ random vectors span
$\mathbb F_p^{d_p}$. This is the probability that a random
$d_p\times k$ matrix over $\mathbb F_p$ has linearly independent
rows, which is $\prod_{i=0}^{d_p-1}(1-p^{i-k})$.
\end{proof}

\begin{theorem}\label{thm:nil}
Let
\[\sigma=1+\sum_{u\ge 1}\left(1-\prod_{j\ge u+1}\zeta(j)^{-1}\right)=2.118456\ldots\]
Then $e(G)<d(G)+2.118456$ for every finite nilpotent group $G$, and
the constant cannot be replaced by a smaller one.
\end{theorem}

\begin{proof}
Let $d=d(G)\ge 1$. Since $d_p\le d$ for every $p$, Theorem~\ref{thm:nilP}
gives, for $k\ge d+1$,
\[P_G(k)\ \ge\ \prod_p\prod_{i=0}^{d-1}\left(1-p^{\,i-k}\right)=\prod_{j=k-d+1}^{k}\zeta(j)^{-1}\ >\ \prod_{j\ge k-d+1}\zeta(j)^{-1}.\]

For $k\le d$ we use only $1-P_G(k)\le 1$, which accounts for $d+1$
terms of (1). Writing $k=d+u$ in the remaining terms gives
$e(G)<d+\sigma$.

For the second statement let $x\ge 2$, let $m$ be the product of the
primes $p\le x$, and let $G_{x}=C_m^{\,d}$. Then $d(G_x)=d$, and
$P_{G_x}(k)=\prod_{p\le x}\prod_{i=0}^{d-1}(1-p^{i-k})$. As
$x\to\infty$ this tends to $0$ for $k\le d$, because
$\sum_p 1/p$ diverges, and to $\prod_{j=k-d+1}^{k}\zeta(j)^{-1}$ for
$k\ge d+1$. Hence $e(G_x)$ tends to
\[\sigma_d=d+1+\sum_{k\ge d+1}\left(1-\prod_{j=k-d+1}^{k}\zeta(j)^{-1}\right),\]
and $\sigma_d-d\to\sigma$ as $d\to\infty$.
\end{proof}

The numbers $\sigma_d$ are the best possible bounds for fixed $d$.
Table~\ref{tab:2} gives the first few.

\begin{table}[ht]
\caption{Supremum $\sigma_d$ of $e(G)$ over finite nilpotent groups $G$ with $d(G)=d$.}\label{tab:2}
\begin{tabular}{lll}
\toprule
$d$ & $\sigma_d$ & $\sigma_d-d$ \\
\midrule
1 & 2.705211 & 1.705211 \\
2 & 3.936158 & 1.936158 \\
3 & 5.032946 & 2.032946 \\
4 & 6.077199 & 2.077199 \\
5 & 7.098256 & 2.098256 \\
6 & 8.108484 & 2.108484 \\
\bottomrule
\end{tabular}
\end{table}

\section{Generalized dihedral groups}

For an abelian group $A$ let
$\mathrm{Dih}(A)=A\rtimes\langle s\rangle$, where $s^2=1$ and
$sas^{-1}=a^{-1}$ for all $a\in A$. Thus $\mathrm{Dih}(C_n)=D_n$.
The elements of $A$ are called rotations and those of the coset $As$
reflections.

\begin{theorem}\label{thm:dihP}
Let $A$ be a finite abelian group. Then for all $k\ge 1$
\[P_{\mathrm{Dih}(A)}(k)=\left(1-2^{-k}\right)\,P_A(k-1).\]
\end{theorem}

\begin{proof}
Let $x_1,\dots,x_k$ be random elements of $\mathrm{Dih}(A)$. They
cannot generate unless at least one of them is a reflection, and this
happens with probability $1-2^{-k}$. Suppose that it does, and let
$x_i=as$ be the first reflection among them. For $j\ne i$ put
$y_j=x_j$ if $x_j$ is a rotation and $y_j=x_jx_i^{-1}$ if it is a
reflection. Every $y_j$ is in $A$, and
$\langle x_1,\dots,x_k\rangle=\langle x_i,\ y_j\ (j\ne i)\rangle$. As
$x_i$ has order $2$ and inverts $A$, it normalizes every subgroup
of $A$, so this group is $B\langle x_i\rangle$ with
$B=\langle y_j\ (j\ne i)\rangle$, and it meets $A$ in $B$. It is
therefore the whole group exactly when $B=A$. Given the index $i$,
given which of the $x_j$ are reflections, and given $x_i$, the
$k-1$ elements $y_j$ are independent and uniform on $A$. So the
conditional probability that $B=A$ is $P_A(k-1)$.
\end{proof}

In particular $d(\mathrm{Dih}(A))=d(A)+1$. We turn to the dihedral
groups themselves.

\begin{theorem}\label{thm:dih}
Let
\[\delta=3+\sum_{k\ge 3}\left(1-(1-2^{-k})\prod_{p>2}\left(1-p^{\,1-k}\right)\right)=3.482504\ldots\]
Then $e(D_n)<\delta$ for every $n\ge 3$, and $\delta$ cannot be
replaced by a smaller number.
\end{theorem}

\begin{proof}
By Theorem~\ref{thm:dihP} and Theorem~\ref{thm:nilP}, $P_{D_n}(k)$ is the product of
$1-2^{-k}$ and the factors $1-p^{1-k}$ for the primes $p$ that
divide $n$. If $n$ is even then $2$ divides $n$ as well, but the
prime $2$ has already been accounted for by the factor $1-2^{-k}$.
So in every case
\[P_{D_n}(k)\ \ge\ (1-2^{-k})\prod_{p>2}\left(1-p^{\,1-k}\right)\qquad(k\ge 3),\]
with strict inequality because only finitely many primes divide $n$.
The terms of (1) with $k\le 2$ contribute at most $3$, and the bound
follows. Taking $n$ to be the product of the odd primes up to $x$
and letting $x\to\infty$ shows that $\delta$ is best possible; the
term $k=2$ tends to $1$ because $\prod_{2<p\le x}(1-1/p)\to 0$.
\end{proof}

\begin{corollary}\label{cor:dih}
Let $A\ne 1$ be a finite abelian group. Then
$e(\mathrm{Dih}(A))<e(A)+1+2^{-d(A)}$.
\end{corollary}

\begin{proof}
By (1) and Theorem~\ref{thm:dihP},
\[e(\mathrm{Dih}(A))=1+\sum_{j\ge 0}\left(1-(1-2^{-j-1})P_A(j)\right)=1+e(A)+\sum_{j\ge d(A)}2^{-j-1}P_A(j),\]
because $P_A(j)=0$ for $j<d(A)$. Since $P_A(j)<1$, the last sum is
less than $\sum_{j\ge d(A)}2^{-j-1}=2^{-d(A)}$.
\end{proof}

\begin{remark}\label{rem:two}
The largest excess we know of for any two-generator supersoluble group
is $2.101074$. It belongs to a group of order $972$ in the list
described in Section 5. Acciaro \cite{Acciaro} gives generation probabilities
for some other common families of groups.
\end{remark}

\section{Supersoluble groups}

\begin{conjecture}\label{conj:ss}
Let
\[\kappa=2+\sum_{u\ge 2}\left(1-\prod_p\ \prod_{t\ge u+1}\left(1-p^{-t}\right)^{p-1}\right)=2.678046\ldots\]
Then $e(G)<d(G)+\kappa$ for every finite supersoluble group $G$, and
$\kappa$ cannot be replaced by a smaller number.
\end{conjecture}

There are two grounds for the conjecture. The first is an outline of a
proof, in which Lemma~\ref{lem:gasch} is combined with a count of the possible chief
factors of order $p$; it is not yet complete. The second is numerical.
Lucas Huang has listed all groups of order at most $1000$ of the form
$V\rtimes H$ with $H$ abelian and $V$ a direct sum of non-trivial
one-dimensional modules for $H$ ($V=0$ is allowed), $7795$ groups
in all. The largest excess in the list is $2.101074$, for a group of
order $972$ with $d(G)=2$, and the largest excess for each fixed
$d(G)$ falls as $d(G)$ goes from $2$ to $6$.

\begin{corollary}[assuming the outline of Conjecture~\ref{conj:ss}]\label{cor:ss}
There is a number $\varepsilon>0$ such that, for every finite
supersoluble group $G$, any $d(G)+2$ random elements of $G$
generate $G$ with probability at least $\varepsilon$.
\end{corollary}

\begin{remark}\label{rem:ss}
If Conjecture~\ref{conj:ss} holds, then supersoluble groups behave towards random
generation as nilpotent groups do: a bounded number of draws beyond
$d(G)$ is enough on average, and the bound does not depend on $G$ or
on $d(G)$.
\end{remark}

\section*{Acknowledgment}

This work was supported by the Estancia Fund for Basic Mathematics under
award EF-2024-017.

\begin{thebibliography}{9}

\bibitem{Acciaro} V. Acciaro, The probability of generating some common families of finite
groups, \emph{Utilitas Math.} 49 (1996), 243--254.

\bibitem{Gaschutz} W. Gaschütz, Die Eulersche Funktion endlicher auflösbarer Gruppen,
\emph{Illinois J. Math.} 3 (1959), 469--476.

\bibitem{Hall} P. Hall, The Eulerian functions of a group, \emph{Quart. J. Math.} 7
(1936), 134--151.

\bibitem{KL} W. M. Kantor and A. Lubotzky, The probability of generating a finite
classical group, \emph{Geom. Dedicata} 36 (1990), 67--87.

\bibitem{Lubotzky} A. Lubotzky, The expected number of random elements to generate a finite
group, \emph{J. Algebra} 257 (2002), 452--459.

\end{thebibliography}

\end{document}
```

## thread\_section\_5.eml

[Open the file](inputs/thread_section_5.eml) · email, 2 KB

```
From: Lucas Huang <lucas@manzanoalgebra.com>
To: Peggy Le <peggy@manzanoalgebra.com>
Cc: Igor Lane <igor@manzanoalgebra.com>, Liam Tanaka <liam@manzanoalgebra.com>
Date: Thu, 11 Jun 2026 09:22:00 -0600
Subject: Re: Section 5, where it stands

Peggy,

I looked for 2.1184 and 2.118 in the bibliography file we keep for the library, and for "nilpotent" together with "random elements". Nothing came up with our constant. The file has about 900 entries and is mostly about algorithms, so it isn't a proper search. I haven't been through MathSciNet. Our subscription lapsed in January.

I don't know the paper Liam means. It isn't in the file.

On numbers: the three sheets in constants_v7.xlsx are the formulas exactly as they stand in the paper. If a formula changes I can't promise to rerun by the end of the month, because I'm on the 4.2 release with Igor.

Lucas

> On Wed, Jun 10, 2026 at 3:47 PM, Liam Tanaka <liam@manzanoalgebra.com> wrote:
>
> Before anyone spends another week on this, isn't 5.1 already known? I remember a theorem of Andrea Lucchini from about 2016: if G is generated by d elements then e(G) is at most d + 2.88 or so. Any finite group, not just supersoluble ones. It was a short paper, and I can't put my hand on it.
>
> If I have that right, then "bounded by d plus a constant" is settled, 5.1 is a special case, and all that's left for us is to bring 2.88 down to 2.678. We should cite it and cut Section 5 to a page.
>
> Liam
>
> > On Tue, Jun 9, 2026 at 5:10 PM, Igor Lane <igor@manzanoalgebra.com> wrote:
> >
> > Peggy,
> >
> > From tomorrow I'm on the character table release full time, so here is where Section 5 stands.
> >
> > The outline is in igor_section5_outline.pdf. I'm happy with the shape of it. Steps 1 to 5 need writing out with proper limits, and step 6 (the groups that show the constant is best possible) needs to be done from scratch, but I don't expect surprises. Lucas's census is comfortably inside the bound everywhere.
> >
> > The .tex of v7 is the current one. Tiffany's comments came in yesterday. I haven't acted on any of them.
> >
> > Igor
```
