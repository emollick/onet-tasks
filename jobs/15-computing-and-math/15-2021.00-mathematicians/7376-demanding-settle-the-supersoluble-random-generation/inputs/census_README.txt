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
