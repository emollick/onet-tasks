# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## mass\_experiments\_2026-02-10.xlsx

[Open the file](inputs/mass_experiments_2026-02-10.xlsx) · Excel workbook, 115 KB

**Sheet: Notes**

| Mass experiments for MSD-26-014, Section 5 |   |
|---|---|
| Prepared by | Wei Carpenter |
| Runs | 4 to 10 February 2026 |
| Sheet | Contents |
| Edges | Conductance of every edge. These are the exact inputs. |
| Masses | The load vectors used in the runs, and the strengths s\_i (row sums of the conductances). The unit vector is not listed. |
| Spectral\_sums | S(mu) and the smallest and largest nonzero finite eigenvalues of L x = lambda M x, for mu = 1, mu = s and mu = load. |
| Indices | Kf, Kf\_x and Kf\_plus computed directly from the resistance matrix, with the comparison described in my email. |
| Resistances | Effective resistance matrix of each network, 6 decimals. |
| Optimizer | Best mass vector found with \|mu\| = 1, 4 decimals, and the value of S there. 50 random starts per network, all agreed. |
| Units | Conductances in per unit. Loads for T11 and G12 in MW scaled to the feeder base, others are made-up test values. |
| Zero masses | Handled by the generalized eigensolver. Infinite eigenvalues dropped. One finite zero eigenvalue in every case, as Lemma 2.4 says. |
| G12 | Line 4-5 was 5.0 in the January runs. It is 6.0 now and everything here uses 6.0. |

**Sheet: Edges**

| Network | Vertex i | Vertex j | Conductance c\_ij |
|---|---|---|---|
| R8 | 1 | 2 | 1 |
| R8 | 2 | 3 | 1 |
| R8 | 3 | 4 | 1 |
| R8 | 4 | 5 | 1 |
| R8 | 5 | 6 | 1 |
| R8 | 6 | 7 | 1 |
| R8 | 7 | 8 | 1 |
| R8 | 8 | 1 | 1 |
| K5 | 1 | 2 | 1 |
| K5 | 1 | 3 | 1 |
| K5 | 1 | 4 | 1 |
| K5 | 1 | 5 | 1 |
| K5 | 2 | 3 | 1 |
| K5 | 2 | 4 | 1 |
| K5 | 2 | 5 | 1 |
| K5 | 3 | 4 | 1 |
| K5 | 3 | 5 | 1 |
| K5 | 4 | 5 | 1 |
| P6 | 1 | 2 | 2 |
| P6 | 2 | 3 | 0.5 |
| P6 | 3 | 4 | 1 |
| P6 | 4 | 5 | 0.8 |
| P6 | 5 | 6 | 1.25 |
| T11 | 1 | 2 | 2.5 |
| T11 | 2 | 3 | 1.6 |
| T11 | 3 | 4 | 2 |
| T11 | 4 | 5 | 0.8 |
| T11 | 2 | 6 | 0.5 |
| T11 | 3 | 7 | 1.25 |
| T11 | 7 | 8 | 1 |
| T11 | 7 | 9 | 12.5 |
| T11 | 4 | 10 | 0.4 |
| T11 | 5 | 11 | 2 |
| M8 | 1 | 2 | 1 |
| M8 | 2 | 3 | 1.2 |
| M8 | 3 | 4 | 0.9 |
| M8 | 4 | 1 | 1.1 |
| M8 | 5 | 6 | 0.8 |
| M8 | 6 | 7 | 1 |
| M8 | 7 | 8 | 1.3 |
| M8 | 8 | 5 | 1 |
| M8 | 1 | 5 | 0.7 |
| M8 | 2 | 6 | 1 |
| M8 | 3 | 7 | 0.9 |
| M8 | 4 | 8 | 1.2 |
| G12 | 1 | 2 | 4 |
| G12 | 1 | 5 | 1.8 |
| G12 | 2 | 3 | 2.2 |
| G12 | 2 | 4 | 2 |
| G12 | 2 | 5 | 2.4 |
| G12 | 3 | 4 | 2.5 |
| G12 | 4 | 5 | 6 |
| G12 | 4 | 7 | 1.5 |
| G12 | 5 | 6 | 1.2 |
| G12 | 6 | 10 | 1.6 |
| G12 | 6 | 11 | 2.8 |
| G12 | 7 | 8 | 1.4 |
| G12 | 7 | 9 | 3 |
| G12 | 9 | 10 | 3.2 |

… (2 more rows in the original file)

**Sheet: Masses**

| Network | Vertex | Strength s\_i | Load mass |
|---|---|---|---|
| R8 | 1 | 2 | 3 |
| R8 | 2 | 2 | 1 |
| R8 | 3 | 2 | 0 |
| R8 | 4 | 2 | 0 |
| R8 | 5 | 2 | 2 |
| R8 | 6 | 2 | 0 |
| R8 | 7 | 2 | 0 |
| R8 | 8 | 2 | 4 |
| K5 | 1 | 4 | 1 |
| K5 | 2 | 4 | 2 |
| K5 | 3 | 4 | 0 |
| K5 | 4 | 4 | 0 |
| K5 | 5 | 4 | 5 |
| P6 | 1 | 2 | 2 |
| P6 | 2 | 2.5 | 1 |
| P6 | 3 | 1.5 | 0 |
| P6 | 4 | 1.8 | 1 |
| P6 | 5 | 2.05 | 0 |
| P6 | 6 | 1.25 | 3 |
| T11 | 1 | 2.5 | 0 |
| T11 | 2 | 4.6 | 0 |
| T11 | 3 | 4.85 | 1.2 |
| T11 | 4 | 3.2 | 0.8 |
| T11 | 5 | 2.8 | 0 |
| T11 | 6 | 0.5 | 2.5 |
| T11 | 7 | 14.75 | 0 |
| T11 | 8 | 1 | 1.6 |
| T11 | 9 | 12.5 | 0.7 |
| T11 | 10 | 0.4 | 3.1 |
| T11 | 11 | 2 | 1.9 |
| M8 | 1 | 2.8 | 1.5 |
| M8 | 2 | 3.2 | 0.5 |
| M8 | 3 | 3 | 0 |
| M8 | 4 | 3.2 | 2 |
| M8 | 5 | 2.5 | 1 |
| M8 | 6 | 2.8 | 0 |
| M8 | 7 | 3.2 | 0.75 |
| M8 | 8 | 3.5 | 3.25 |
| G12 | 1 | 5.8 | 0 |
| G12 | 2 | 10.6 | 2.2 |
| G12 | 3 | 4.7 | 9.4 |
| G12 | 4 | 12 | 4.8 |
| G12 | 5 | 11.4 | 0.8 |
| G12 | 6 | 5.6 | 1.1 |
| G12 | 7 | 5.9 | 0 |
| G12 | 8 | 1.4 | 0 |
| G12 | 9 | 6.2 | 3 |
| G12 | 10 | 6.8 | 0.9 |
| G12 | 11 | 5.8 | 0.4 |
| G12 | 12 | 1 | 1.5 |

**Sheet: Spectral\_sums**

| Network | n | Mass vector | Total mass \|mu\| | Vertices with mass &gt; 0 | lambda\_2 | lambda\_max | S(mu) |
|---|---|---|---|---|---|---|---|
| R8 | 8 | 1 | 8 | 8 | 0.5858 | 4 | 5.25 |
| R8 | 8 | s | 16 | 8 | 0.2929 | 2 | 10.5 |
| R8 | 8 | load | 10 | 4 | 0.3747 | 1.716 | 4.9875 |
| K5 | 5 | 1 | 5 | 5 | 5 | 5 | 0.8 |
| K5 | 5 | s | 20 | 5 | 1.25 | 1.25 | 3.2 |
| K5 | 5 | load | 8 | 3 | 1.6667 | 4 | 0.85 |
| P6 | 6 | 1 | 6 | 6 | 0.2101 | 4.3257 | 6.9167 |
| P6 | 6 | s | 11.1 | 6 | 0.11 | 2 | 12.714 |
| P6 | 6 | load | 7 | 4 | 0.1252 | 3.2631 | 9.3714 |
| T11 | 11 | 1 | 11 | 11 | 0.2601 | 26.2376 | 12.3182 |
| T11 | 11 | s | 49.1 | 11 | 0.0732 | 2 | 28.1217 |
| T11 | 11 | load | 11.8 | 7 | 0.1251 | 5.6407 | 18.0674 |
| M8 | 8 | 1 | 8 | 8 | 1.8537 | 6.1669 | 2.4311 |
| M8 | 8 | s | 24.2 | 8 | 0.6077 | 2 | 7.2871 |
| M8 | 8 | load | 9 | 6 | 1.1568 | 5.7189 | 2.2428 |
| G12 | 12 | 1 | 12 | 12 | 0.5805 | 18.2384 | 4.6914 |
| G12 | 12 | s | 77.2 | 12 | 0.1123 | 1.8534 | 19.9188 |
| G12 | 12 | load | 24.1 | 9 | 0.2907 | 17.0187 | 6.5356 |

**Sheet: Indices**

| Network | n | \|s\| | Kf | Kf\_x | Kf\_plus | Kf\_plus/(n\|s\|) | Kf/n^2 + Kf\_x/\|s\|^2 | Difference |
|---|---|---|---|---|---|---|---|---|
| R8 | 8 | 16 | 42 | 168 | 168 | 1.3125 | 1.3125 | 0 |
| K5 | 5 | 20 | 4 | 64 | 32 | 0.32 | 0.32 | 0 |
| P6 | 6 | 11.1 | 41.5 | 141.125 | 154.13 | 2.3143 | 2.2982 | 0.0161 |
| T11 | 11 | 49.1 | 135.5 | 1380.78 | 994.37 | 1.8411 | 1.6926 | 0.1485 |
| M8 | 8 | 24.2 | 19.4485 | 176.347 | 117.213 | 0.6054 | 0.605 | 0.0004 |
| G12 | 12 | 77.2 | 56.2968 | 1537.73 | 619.067 | 0.6682 | 0.649 | 0.0193 |

**Sheet: Resistances**

| R8: Ring, 8 vertices, unit conductances |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R\_ij | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |   |   |   |   |
| 1 | 0 | 0.875 | 1.5 | 1.875 | 2 | 1.875 | 1.5 | 0.875 |   |   |   |   |
| 2 | 0.875 | 0 | 0.875 | 1.5 | 1.875 | 2 | 1.875 | 1.5 |   |   |   |   |
| 3 | 1.5 | 0.875 | 0 | 0.875 | 1.5 | 1.875 | 2 | 1.875 |   |   |   |   |
| 4 | 1.875 | 1.5 | 0.875 | 0 | 0.875 | 1.5 | 1.875 | 2 |   |   |   |   |
| 5 | 2 | 1.875 | 1.5 | 0.875 | 0 | 0.875 | 1.5 | 1.875 |   |   |   |   |
| 6 | 1.875 | 2 | 1.875 | 1.5 | 0.875 | 0 | 0.875 | 1.5 |   |   |   |   |
| 7 | 1.5 | 1.875 | 2 | 1.875 | 1.5 | 0.875 | 0 | 0.875 |   |   |   |   |
| 8 | 0.875 | 1.5 | 1.875 | 2 | 1.875 | 1.5 | 0.875 | 0 |   |   |   |   |
| K5: Complete graph on 5 vertices, unit conductances |   |   |   |   |   |   |   |   |   |   |   |   |
| R\_ij | 1 | 2 | 3 | 4 | 5 |   |   |   |   |   |   |   |
| 1 | 0 | 0.4 | 0.4 | 0.4 | 0.4 |   |   |   |   |   |   |   |
| 2 | 0.4 | 0 | 0.4 | 0.4 | 0.4 |   |   |   |   |   |   |   |
| 3 | 0.4 | 0.4 | 0 | 0.4 | 0.4 |   |   |   |   |   |   |   |
| 4 | 0.4 | 0.4 | 0.4 | 0 | 0.4 |   |   |   |   |   |   |   |
| 5 | 0.4 | 0.4 | 0.4 | 0.4 | 0 |   |   |   |   |   |   |   |
| P6: Path, 6 vertices, unequal conductances |   |   |   |   |   |   |   |   |   |   |   |   |
| R\_ij | 1 | 2 | 3 | 4 | 5 | 6 |   |   |   |   |   |   |
| 1 | 0 | 0.5 | 2.5 | 3.5 | 4.75 | 5.55 |   |   |   |   |   |   |
| 2 | 0.5 | 0 | 2 | 3 | 4.25 | 5.05 |   |   |   |   |   |   |
| 3 | 2.5 | 2 | 0 | 1 | 2.25 | 3.05 |   |   |   |   |   |   |
| 4 | 3.5 | 3 | 1 | 0 | 1.25 | 2.05 |   |   |   |   |   |   |
| 5 | 4.75 | 4.25 | 2.25 | 1.25 | 0 | 0.8 |   |   |   |   |   |   |
| 6 | 5.55 | 5.05 | 3.05 | 2.05 | 0.8 | 0 |   |   |   |   |   |   |
| T11: Radial feeder (tree), 11 vertices |   |   |   |   |   |   |   |   |   |   |   |   |
| R\_ij | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |   |
| 1 | 0 | 0.4 | 1.025 | 1.525 | 2.775 | 2.4 | 1.825 | 2.825 | 1.905 | 4.025 | 3.275 |   |
| 2 | 0.4 | 0 | 0.625 | 1.125 | 2.375 | 2 | 1.425 | 2.425 | 1.505 | 3.625 | 2.875 |   |
| 3 | 1.025 | 0.625 | 0 | 0.5 | 1.75 | 2.625 | 0.8 | 1.8 | 0.88 | 3 | 2.25 |   |
| 4 | 1.525 | 1.125 | 0.5 | 0 | 1.25 | 3.125 | 1.3 | 2.3 | 1.38 | 2.5 | 1.75 |   |
| 5 | 2.775 | 2.375 | 1.75 | 1.25 | 0 | 4.375 | 2.55 | 3.55 | 2.63 | 3.75 | 0.5 |   |
| 6 | 2.4 | 2 | 2.625 | 3.125 | 4.375 | 0 | 3.425 | 4.425 | 3.505 | 5.625 | 4.875 |   |
| 7 | 1.825 | 1.425 | 0.8 | 1.3 | 2.55 | 3.425 | 0 | 1 | 0.08 | 3.8 | 3.05 |   |
| 8 | 2.825 | 2.425 | 1.8 | 2.3 | 3.55 | 4.425 | 1 | 0 | 1.08 | 4.8 | 4.05 |   |
| 9 | 1.905 | 1.505 | 0.88 | 1.38 | 2.63 | 3.505 | 0.08 | 1.08 | 0 | 3.88 | 3.13 |   |
| 10 | 4.025 | 3.625 | 3 | 2.5 | 3.75 | 5.625 | 3.8 | 4.8 | 3.88 | 0 | 4.25 |   |
| 11 | 3.275 | 2.875 | 2.25 | 1.75 | 0.5 | 4.875 | 3.05 | 4.05 | 3.13 | 4.25 | 0 |   |
| M8: Meshed network, 8 vertices (cube graph, unequal conductances) |   |   |   |   |   |   |   |   |   |   |   |   |
| R\_ij | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |   |   |   |   |
| 1 | 0 | 0.5926 | 0.7523 | 0.558 | 0.7078 | 0.8155 | 0.8384 | 0.7411 |   |   |   |   |
| 2 | 0.5926 | 0 | 0.5282 | 0.7151 | 0.8208 | 0.5955 | 0.7244 | 0.7849 |   |   |   |   |
| 3 | 0.7523 | 0.5282 | 0 | 0.5965 | 0.8916 | 0.76 | 0.6002 | 0.7183 |   |   |   |   |
| 4 | 0.558 | 0.7151 | 0.5965 | 0 | 0.7844 | 0.8366 | 0.7134 | 0.5252 |   |   |   |   |
| 5 | 0.7078 | 0.8208 | 0.8916 | 0.7844 | 0 | 0.671 | 0.7717 | 0.5917 |   |   |   |   |
| 6 | 0.8155 | 0.5955 | 0.76 | 0.8366 | 0.671 | 0 | 0.5814 | 0.7306 |   |   |   |   |
| 7 | 0.8384 | 0.7244 | 0.6002 | 0.7134 | 0.7717 | 0.5814 | 0 | 0.5012 |   |   |   |   |
| 8 | 0.7411 | 0.7849 | 0.7183 | 0.5252 | 0.5917 | 0.7306 | 0.5012 | 0 |   |   |   |   |
| G12: Test grid, 12 vertices, 16 lines |   |   |   |   |   |   |   |   |   |   |   |   |
| R\_ij | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| 1 | 0 | 0.1891 | 0.4151 | 0.2992 | 0.255 | 0.7986 | 0.7527 | 1.467 | 0.8531 | 0.8707 | 0.9612 | 1.9612 |
| 2 | 0.1891 | 0 | 0.2643 | 0.1821 | 0.1736 | 0.7054 | 0.6451 | 1.3594 | 0.7502 | 0.7723 | 0.8658 | 1.8658 |
| 3 | 0.4151 | 0.2643 | 0 | 0.2527 | 0.3144 | 0.8228 | 0.7344 | 1.4487 | 0.8488 | 0.8796 | 0.979 | 1.979 |
| 4 | 0.2992 | 0.1821 | 0.2527 | 0 | 0.1236 | 0.6114 | 0.4981 | 1.2124 | 0.6208 | 0.6593 | 0.7639 | 1.7639 |
| 5 | 0.255 | 0.1736 | 0.3144 | 0.1236 | 0 | 0.57 | 0.556 | 1.2703 | 0.6458 | 0.6535 | 0.7373 | 1.7373 |
| 6 | 0.7986 | 0.7054 | 0.8228 | 0.6114 | 0.57 | 0 | 0.6226 | 1.3368 | 0.5017 | 0.3119 | 0.2625 | 1.2625 |
| 7 | 0.7527 | 0.6451 | 0.7344 | 0.4981 | 0.556 | 0.6226 | 0 | 0.7143 | 0.2912 | 0.4877 | 0.6989 | 1.6989 |
| 8 | 1.467 | 1.3594 | 1.4487 | 1.2124 | 1.2703 | 1.3368 | 0.7143 | 0 | 1.0055 | 1.202 | 1.4132 | 2.4132 |
| 9 | 0.8531 | 0.7502 | 0.8488 | 0.6208 | 0.6458 | 0.5017 | 0.2912 | 1.0055 | 0 | 0.2755 | 0.54 | 1.54 |
| 10 | 0.8707 | 0.7723 | 0.8796 | 0.6593 | 0.6535 | 0.3119 | 0.4877 | 1.202 | 0.2755 | 0 | 0.3145 | 1.3145 |

… (2 more rows in the original file)

**Sheet: Optimizer**

| Vertex | R8 | K5 | P6 | T11 | M8 | G12 |
|---|---|---|---|---|---|---|
| 1 | 0.125 | 0.2 | 0.5 | 0 | 0.1491 | 0.1285 |
| 2 | 0.125 | 0.2 | 0 | 0 | 0.089 | 0 |
| 3 | 0.125 | 0.2 | 0 | 0 | 0.1446 | 0.1304 |
| 4 | 0.125 | 0.2 | 0 | 0 | 0.1096 | 0 |
| 5 | 0.125 | 0.2 | 0 | 0 | 0.188 | 0 |
| 6 | 0.125 |   | 0.5 | 0.2996 | 0.1431 | 0 |
| 7 | 0.125 |   |   | 0 | 0.1134 | 0 |
| 8 | 0.125 |   |   | 0.2078 | 0.0632 | 0.343 |
| 9 |   |   |   | 0 |   | 0 |
| 10 |   |   |   | 0.2911 |   | 0 |
| 11 |   |   |   | 0.2015 |   | 0 |
| 12 |   |   |   |   |   | 0.398 |
| S at optimum | 0.6562 | 0.16 | 1.3875 | 1.7696 | 0.3072 | 0.669 |

## network\_indices\_draft\_0.6.pdf

[Open the file](inputs/network_indices_draft_0.6.pdf) · PDF, 78 KB

```
--- page 1 of 4 ---
Kirchhoff-type indices, Kemeny’s constant and vertex masses on
weighted networks
Ingrid Black, Samantha Abebe and Wei Carpenter
Mathematical Sciences Division, Halsted Research Institute, Chicago, IL
MSD-26-014. Working draft 0.6, 11 February 2026
1 Introduction
Many scalar measures of how well a network is connected are built from the effective resistances between
its vertices. Klein and Randić [7] showed that effective resistance is a metric and introduced the sum of all
pairwise resistances, now called the Kirchhoff index. Gutman and Mohar [5] expressed it through the
reciprocals of the nonzero Laplacian eigenvalues. Chen and Zhang [1] weighted each pair by the product
of the two degrees and found a formula of the same shape for the normalized Laplacian. Gutman, Feng
and Yu [4] weighted each pair by the sum of the two degrees. At the Institute the power networks group
uses the Kirchhoff index as a planning measure for transmission grids.
A separate literature studies Kemeny’s constant of a Markov chain, the expected time to reach a target
drawn from the stationary distribution. It does not depend on the starting state, and it too is a sum of
reciprocals, this time of one minus each nontrivial eigenvalue of the transition matrix [6, 8]. The
stochastic modeling group uses it to compare inspection routes.
The formulas resemble one another closely but have been proved one at a time, by different methods. In
this paper we attach a nonnegative mass to each vertex and study the sum of reciprocal eigenvalues as a
function of the masses. Section 2 fixes notation and collects known facts. Section 3 treats arbitrary masses
and recovers the known formulas. Section 4 asks how a fixed total mass should be distributed to make the
spectral sum as large as possible. Section 5 reports computations.
2 Preliminaries
2.1 Networks
Let 𝐺 be a connected network on the vertex set 𝑉= {1, …, 𝑛} with 𝑛≥2. Each edge {𝑖, 𝑗} has a
conductance 𝑐𝑖𝑗= 𝑐𝑗𝑖> 0, and 𝑐𝑖𝑗= 0 when 𝑖 and 𝑗 are not adjacent. There are no loops. The strength
of vertex 𝑖 is 𝑠𝑖= ∑𝑗𝑐𝑖𝑗, and 𝑠= (𝑠1, …, 𝑠𝑛)𝑇. For a vector 𝑥 with nonnegative entries we write
|𝑥| = ∑𝑖𝑥𝑖. Thus |𝑠| is twice the sum of all conductances. If all conductances are 1, then 𝑠𝑖 is the degree
of 𝑖 and |𝑠| is twice the number of edges.
The Laplacian is 𝐿= diag (𝑠) −(𝑐𝑖𝑗). It is symmetric and positive semidefinite, and since 𝐺 is
connected its kernel is spanned by the all-ones vector 𝟏. We write 𝐿+ for its Moore–Penrose inverse, so
that
𝐿𝐿+ = 𝐿+𝐿= 𝐼−1
𝑛𝟏𝟏𝑇,
𝐿+𝟏= 0.
(2.1)
1

--- page 2 of 4 ---
□
2.2 Effective resistance
Let 𝑒𝑖 be the 𝑖-th unit vector. The effective resistance between 𝑖 and 𝑗 is
𝑅𝑖𝑗= (𝑒𝑖−𝑒𝑗)𝑇𝐿+(𝑒𝑖−𝑒𝑗) = 𝐿𝑖𝑖
+ + 𝐿𝑗𝑗
+ −2𝐿𝑖𝑗
+ ,
(2.2)
and 𝑅= (𝑅𝑖𝑗) is the resistance matrix. In particular 𝑅𝑖𝑖= 0. We use two standard facts.
Fact 2.1 (Foster [3]). The sum of 𝑐𝑖𝑗𝑅𝑖𝑗 over all edges {𝑖, 𝑗} of 𝐺 equals 𝑛−1.
Fact 2.2 (Kron reduction, see Dörfler and Bullo [2]). Let 𝑊⊂𝑉 have at least two elements, let
𝑈= 𝑉\𝑊 be nonempty, and write 𝐿 in blocks. Then
𝐿/𝑊= 𝐿𝑊𝑊−𝐿𝑊𝑈𝐿𝑈𝑈
−1 𝐿𝑈𝑊
(2.3)
is the Laplacian of a connected network on 𝑊, and the effective resistance between two vertices of 𝑊 is
the same in this network as in 𝐺.
2.3 The random walk
The random walk on 𝐺 moves from 𝑖 to 𝑗 with probability 𝑝𝑖𝑗= 𝑐𝑖𝑗/𝑠𝑖. Its stationary distribution is
𝜋= 𝑠/|𝑠|. The transition matrix 𝑃= (𝑝𝑖𝑗) is similar to a symmetric matrix, and we list its eigenvalues as
1 = 𝜌1 > 𝜌2 ≥… ≥𝜌𝑛≥−1. Let ℎ𝑖𝑗 be the expected number of steps to reach 𝑗 from 𝑖, with
ℎ𝑗𝑗= 0.
Fact 2.3 (Tetali [9]). For all 𝑖 and 𝑗,
ℎ𝑖𝑗= 1
2 ∑
𝑘
𝑠𝑘(𝑅𝑖𝑗+ 𝑅𝑗𝑘−𝑅𝑖𝑘).
(2.4)
Kemeny’s constant is 𝐾= ∑𝑗𝜋𝑗ℎ𝑖𝑗, which is the same for every starting vertex 𝑖.
2.4 Vertex masses and the spectral sum
A mass vector is a vector 𝜇= (𝜇1, …, 𝜇𝑛)𝑇 with 𝜇𝑖≥0 for all 𝑖 and |𝜇| > 0. Its support is
supp 𝜇= {𝑖: 𝜇𝑖> 0}, and 𝑀= diag (𝜇). Masses of zero are allowed because transfer buses carry no
load and some inspection points have no dwell time. We consider the generalized eigenvalue problem
𝐿𝑥= 𝜆𝑀𝑥,
𝑥≠0.
(2.5)
Lemma 2.4. Let 𝑟 be the number of elements of supp 𝜇. Then (2.5) has exactly 𝑟 finite eigenvalues
counted with multiplicity. They are real and nonnegative, and 0 is a simple eigenvalue.
Proof. Let 𝑊= supp 𝜇 and 𝑈= 𝑉\𝑊. If 𝑈 is empty, then (2.5) is equivalent to the ordinary
eigenvalue problem for 𝑀−1/2𝐿𝑀−1/2, which is symmetric and positive semidefinite with a one-
dimensional kernel. If 𝑈 is not empty, the rows of (2.5) belonging to 𝑈 read 𝐿𝑈𝑊𝑥𝑊+ 𝐿𝑈𝑈𝑥𝑈= 0.
Since 𝐺 is connected, 𝐿𝑈𝑈 is invertible, so 𝑥𝑈 is determined by 𝑥𝑊 and the remaining rows become
(𝐿/𝑊)𝑥𝑊= 𝜆𝑀𝑊𝑊𝑥𝑊. For 𝑟≥2 Fact 2.2 reduces this to the first case. For 𝑟= 1 the matrix 𝐿/𝑊
is the number 0.
We write the finite eigenvalues as 0 = 𝜆1 < 𝜆2 ≤… ≤𝜆𝑟, where 𝜆𝑘= 𝜆𝑘(𝜇), and define the spectral
sum
2

--- page 3 of 4 ---
𝑆(𝜇) =
𝑟
∑
𝑘= 2
1
𝜆𝑘(𝜇),
(2.6)
with 𝑆(𝜇) = 0 when 𝑟= 1. Scaling the masses scales the sum: 𝑆(𝑡𝜇) = 𝑡𝑆(𝜇) for 𝑡> 0.
When every mass is positive, −𝑀−1𝐿 is the generator of a continuous-time Markov chain on 𝑉. The
chain stays at 𝑖 for an exponential time with mean 𝜇𝑖/𝑠𝑖 and then moves as the random walk does. Its
stationary distribution is 𝜇/|𝜇|.
Two choices of mass are classical. For 𝜇= 𝟏 the numbers 𝜆𝑘 are the Laplacian eigenvalues. For 𝜇= 𝑠
they are the eigenvalues of the normalized Laplacian, and 𝜆𝑘(𝑠) = 1 −𝜌𝑘.
2.5 Four invariants
Table 1 lists the invariants we want to treat together. Sums over 𝑖< 𝑗 run over all unordered pairs of
vertices.
Table 1: Invariants and their known spectral formulas.
Invariant
Definition
Spectral formula
Source
Kirchhoff index
Kf = ∑𝑖< 𝑗𝑅𝑖𝑗
Kf = 𝑛𝑆(𝟏)
[5, 7]
Multiplicative index
Kf× = ∑𝑖< 𝑗𝑠𝑖𝑠𝑗𝑅𝑖𝑗
Kf× = |𝑠| 𝑆(𝑠)
[1]
Kemeny’s constant
𝐾= ∑𝑗𝜋𝑗ℎ𝑖𝑗
𝐾= 𝑆(𝑠) = ∑𝑘≥2 (1 −𝜌𝑘)−1
[6, 8]
Additive index
Kf+ = ∑𝑖< 𝑗(𝑠𝑖+ 𝑠𝑗)𝑅𝑖𝑗
none that we have
[4]
3 Arbitrary masses
[SA to write]
4 The largest spectral sum for a given total mass
[SA to write]
5 Computations
We used six networks. R8 is the ring on 8 vertices and K5 the complete graph on 5 vertices, both with unit
conductances. P6 is a path with unequal conductances. T11 is a tree on 11 vertices modeled on a radial
distribution feeder. M8 is the graph of the cube with unequal conductances. G12 is a test grid with 12
vertices and 16 lines. The conductances are given in the accompanying workbook.
For each network we computed 𝑆(𝜇) for three mass vectors: 𝜇= 𝟏, 𝜇= 𝑠, and a load vector in which
some vertices have mass zero. Eigenvalues were computed in double precision from (2.5), and infinite
eigenvalues were discarded.
We also maximized 𝑆(𝜇) numerically over all mass vectors with |𝜇| = 1, using a projected gradient
method from 50 random starting points. On every network all 50 runs ended at the same mass vector to
3

--- page 4 of 4 ---
the four decimals reported.
References
[1] H. Chen and F. Zhang, Resistance distance and the normalized Laplacian spectrum, Discrete Appl.
Math. 155 (2007), 654–661.
[2] F. Dörfler and F. Bullo, Kron reduction of graphs with applications to electrical networks, IEEE Trans.
Circuits Syst. I 60 (2013), 150–163.
[3] R. M. Foster, The average impedance of an electrical network, in: Contributions to Applied Mechanics
(Reissner Anniversary Volume), Edwards Brothers, Ann Arbor, 1949, 333–340.
[4] I. Gutman, L. Feng and G. Yu, Degree resistance distance of unicyclic graphs, Trans. Comb. 1 (2012),
27–40.
[5] I. Gutman and B. Mohar, The quasi-Wiener and the Kirchhoff indices coincide, J. Chem. Inf. Comput.
Sci. 36 (1996), 982–985.
[6] J. G. Kemeny and J. L. Snell, Finite Markov Chains, Van Nostrand, Princeton, 1960.
[7] D. J. Klein and M. Randić, Resistance distance, J. Math. Chem. 12 (1993), 81–95.
[8] M. Levene and G. Loizou, Kemeny’s constant and the random surfer, Amer. Math. Monthly 109
(2002), 741–745.
[9] P. Tetali, Random walks and the effective resistance of networks, J. Theoret. Probab. 4 (1991), 101–
109.
4
```

## network\_indices\_draft\_0.6.tex

[Open the file](inputs/network_indices_draft_0.6.tex) · LaTeX, 11 KB

```
% MSD-26-014  Working draft 0.6, 11 February 2026
% Sections 1 and 2 IB, Sections 3 and 4 SA, Section 5 WC
\documentclass[11pt]{article}
\usepackage[letterpaper,margin=1in]{geometry}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{amsmath,amssymb,amsthm}
\usepackage{booktabs}

\numberwithin{equation}{section}
\theoremstyle{plain}
\newtheorem{theorem}{Theorem}[section]
\newtheorem{proposition}[theorem]{Proposition}
\newtheorem{lemma}[theorem]{Lemma}
\newtheorem{corollary}[theorem]{Corollary}
\newtheorem{fact}[theorem]{Fact}
\theoremstyle{definition}
\newtheorem{example}[theorem]{Example}
\newtheorem{remark}[theorem]{Remark}

\newcommand{\one}{\mathbf{1}}
\newcommand{\Kf}{\mathrm{Kf}}
\newcommand{\Kfx}{\mathrm{Kf}^{\times}}
\newcommand{\Kfp}{\mathrm{Kf}^{+}}
\newcommand{\diag}{\operatorname{diag}}
\newcommand{\supp}{\operatorname{supp}}

\title{Kirchhoff-type indices, Kemeny's constant and vertex masses on weighted networks}
\author{Ingrid Black, Samantha Abebe and Wei Carpenter\\
Mathematical Sciences Division, Halsted Research Institute, Chicago, IL}
\date{MSD-26-014. Working draft 0.6, 11 February 2026}

\begin{document}
\maketitle

\section{Introduction}\label{sec:intro}

% IB: first pass, literature paragraph still to be extended

Many scalar measures of how well a network is connected are built from the effective resistances between its vertices. Klein and Randi\'c \cite{KleinRandic} showed that effective resistance is a metric and introduced the sum of all pairwise resistances, now called the Kirchhoff index. Gutman and Mohar \cite{GutmanMohar} expressed it through the reciprocals of the nonzero Laplacian eigenvalues. Chen and Zhang \cite{ChenZhang} weighted each pair by the product of the two degrees and found a formula of the same shape for the normalized Laplacian. Gutman, Feng and Yu \cite{GutmanFengYu} weighted each pair by the sum of the two degrees. At the Institute the power networks group uses the Kirchhoff index as a planning measure for transmission grids.

A separate literature studies Kemeny's constant of a Markov chain, the expected time to reach a target drawn from the stationary distribution. It does not depend on the starting state, and it too is a sum of reciprocals, this time of one minus each nontrivial eigenvalue of the transition matrix \cite{KemenySnell,LeveneLoizou}. The stochastic modeling group uses it to compare inspection routes.

The formulas resemble one another closely but have been proved one at a time, by different methods. In this paper we attach a nonnegative mass to each vertex and study the sum of reciprocal eigenvalues as a function of the masses. Section~\ref{sec:prelim} fixes notation and collects known facts. Section~\ref{sec:masses} treats arbitrary masses and recovers the known formulas. Section~\ref{sec:largest} asks how a fixed total mass should be distributed to make the spectral sum as large as possible. Section~\ref{sec:comp} reports computations.

\section{Preliminaries}\label{sec:prelim}

\subsection{Networks}

Let $G$ be a connected network on the vertex set $V=\{1,\dots,n\}$ with $n\ge 2$. Each edge $\{i,j\}$ has a conductance $c_{ij}=c_{ji}>0$, and $c_{ij}=0$ when $i$ and $j$ are not adjacent. There are no loops. The strength of vertex $i$ is $s_i=\sum_j c_{ij}$, and $s=(s_1,\dots,s_n)^{T}$. For a vector $x$ with nonnegative entries we write $|x|=\sum_i x_i$. Thus $|s|$ is twice the sum of all conductances. If all conductances are 1, then $s_i$ is the degree of $i$ and $|s|$ is twice the number of edges.

The Laplacian is $L=\diag(s)-(c_{ij})$. It is symmetric and positive semidefinite, and since $G$ is connected its kernel is spanned by the all-ones vector $\one$. We write $L^{+}$ for its Moore--Penrose inverse, so that
\begin{equation}\label{eq:pinv}
L L^{+}=L^{+}L=I-\frac{1}{n}\one\one^{T},\qquad L^{+}\one=0.
\end{equation}

\subsection{Effective resistance}

Let $e_i$ be the $i$-th unit vector. The effective resistance between $i$ and $j$ is
\begin{equation}\label{eq:R}
R_{ij}=(e_i-e_j)^{T}L^{+}(e_i-e_j)=L^{+}_{ii}+L^{+}_{jj}-2L^{+}_{ij},
\end{equation}
and $R=(R_{ij})$ is the resistance matrix. In particular $R_{ii}=0$. We use two standard facts.

\begin{fact}[Foster \cite{Foster}]\label{fact:foster}
The sum of $c_{ij}R_{ij}$ over all edges $\{i,j\}$ of $G$ equals $n-1$.
\end{fact}

\begin{fact}[Kron reduction, see D\"orfler and Bullo \cite{DorflerBullo}]\label{fact:kron}
Let $W\subset V$ have at least two elements, let $U=V\setminus W$ be nonempty, and write $L$ in blocks. Then
\begin{equation}\label{eq:kron}
L/W=L_{WW}-L_{WU}L_{UU}^{-1}L_{UW}
\end{equation}
is the Laplacian of a connected network on $W$, and the effective resistance between two vertices of $W$ is the same in this network as in $G$.
\end{fact}

\subsection{The random walk}

The random walk on $G$ moves from $i$ to $j$ with probability $p_{ij}=c_{ij}/s_i$. Its stationary distribution is $\pi=s/|s|$. The transition matrix $P=(p_{ij})$ is similar to a symmetric matrix, and we list its eigenvalues as $1=\rho_1>\rho_2\ge\dots\ge\rho_n\ge -1$. Let $h_{ij}$ be the expected number of steps to reach $j$ from $i$, with $h_{jj}=0$.

\begin{fact}[Tetali \cite{Tetali}]\label{fact:tetali}
For all $i$ and $j$,
\begin{equation}\label{eq:hit}
h_{ij}=\frac{1}{2}\sum_{k} s_k\,(R_{ij}+R_{jk}-R_{ik}).
\end{equation}
\end{fact}

Kemeny's constant is $K=\sum_j \pi_j h_{ij}$, which is the same for every starting vertex $i$.

\subsection{Vertex masses and the spectral sum}

A mass vector is a vector $\mu=(\mu_1,\dots,\mu_n)^{T}$ with $\mu_i\ge 0$ for all $i$ and $|\mu|>0$. Its support is $\supp\mu=\{i:\mu_i>0\}$, and $M=\diag(\mu)$. Masses of zero are allowed because transfer buses carry no load and some inspection points have no dwell time. We consider the generalized eigenvalue problem
\begin{equation}\label{eq:pencil}
Lx=\lambda Mx,\qquad x\neq 0.
\end{equation}

\begin{lemma}\label{lem:finite}
Let $r$ be the number of elements of $\supp\mu$. Then \eqref{eq:pencil} has exactly $r$ finite eigenvalues counted with multiplicity. They are real and nonnegative, and $0$ is a simple eigenvalue.
\end{lemma}

\begin{proof}
Let $W=\supp\mu$ and $U=V\setminus W$. If $U$ is empty, then \eqref{eq:pencil} is equivalent to the ordinary eigenvalue problem for $M^{-1/2}LM^{-1/2}$, which is symmetric and positive semidefinite with a one-dimensional kernel. If $U$ is not empty, the rows of \eqref{eq:pencil} belonging to $U$ read $L_{UW}x_W+L_{UU}x_U=0$. Since $G$ is connected, $L_{UU}$ is invertible, so $x_U$ is determined by $x_W$ and the remaining rows become $(L/W)x_W=\lambda M_{WW}x_W$. For $r\ge 2$ Fact~\ref{fact:kron} reduces this to the first case. For $r=1$ the matrix $L/W$ is the number $0$.
\end{proof}

We write the finite eigenvalues as $0=\lambda_1<\lambda_2\le\dots\le\lambda_r$, where $\lambda_k=\lambda_k(\mu)$, and define the spectral sum
\begin{equation}\label{eq:S}
S(\mu)=\sum_{k=2}^{r}\frac{1}{\lambda_k(\mu)},
\end{equation}
with $S(\mu)=0$ when $r=1$. Scaling the masses scales the sum: $S(t\mu)=t\,S(\mu)$ for $t>0$.

When every mass is positive, $-M^{-1}L$ is the generator of a continuous-time Markov chain on $V$. The chain stays at $i$ for an exponential time with mean $\mu_i/s_i$ and then moves as the random walk does. Its stationary distribution is $\mu/|\mu|$.

Two choices of mass are classical. For $\mu=\one$ the numbers $\lambda_k$ are the Laplacian eigenvalues. For $\mu=s$ they are the eigenvalues of the normalized Laplacian, and $\lambda_k(s)=1-\rho_k$.

\subsection{Four invariants}

Table~\ref{tab:inv} lists the invariants we want to treat together. Sums over $i<j$ run over all unordered pairs of vertices.

\begin{table}[ht]
\centering
\caption{Invariants and their known spectral formulas.}\label{tab:inv}
\begin{tabular}{llll}
\toprule
Invariant & Definition & Spectral formula & Source \\
\midrule
Kirchhoff index & $\Kf=\sum_{i<j}R_{ij}$ & $\Kf=n\,S(\one)$ & \cite{GutmanMohar,KleinRandic} \\
Multiplicative index & $\Kfx=\sum_{i<j}s_i s_j R_{ij}$ & $\Kfx=|s|\,S(s)$ & \cite{ChenZhang} \\
Kemeny's constant & $K=\sum_j \pi_j h_{ij}$ & $K=S(s)=\sum_{k\ge 2}(1-\rho_k)^{-1}$ & \cite{KemenySnell,LeveneLoizou} \\
Additive index & $\Kfp=\sum_{i<j}(s_i+s_j)R_{ij}$ & none that we have & \cite{GutmanFengYu} \\
\bottomrule
\end{tabular}
\end{table}

\section{Arbitrary masses}\label{sec:masses}

% SA to write

\section{The largest spectral sum for a given total mass}\label{sec:largest}

% SA to write

\section{Computations}\label{sec:comp}

% WC: discussion to follow once Sections 3 and 4 are in

We used six networks. R8 is the ring on 8 vertices and K5 the complete graph on 5 vertices, both with unit conductances. P6 is a path with unequal conductances. T11 is a tree on 11 vertices modeled on a radial distribution feeder. M8 is the graph of the cube with unequal conductances. G12 is a test grid with 12 vertices and 16 lines. The conductances are given in the accompanying workbook.

For each network we computed $S(\mu)$ for three mass vectors: $\mu=\one$, $\mu=s$, and a load vector in which some vertices have mass zero. Eigenvalues were computed in double precision from \eqref{eq:pencil}, and infinite eigenvalues were discarded.

We also maximized $S(\mu)$ numerically over all mass vectors with $|\mu|=1$, using a projected gradient method from 50 random starting points. On every network all 50 runs ended at the same mass vector to the four decimals reported.

\begin{thebibliography}{9}

\bibitem{ChenZhang} H. Chen and F. Zhang, Resistance distance and the normalized Laplacian spectrum, \emph{Discrete Appl. Math.} 155 (2007), 654--661.

\bibitem{DorflerBullo} F. D\"orfler and F. Bullo, Kron reduction of graphs with applications to electrical networks, \emph{IEEE Trans. Circuits Syst. I} 60 (2013), 150--163.

\bibitem{Foster} R. M. Foster, The average impedance of an electrical network, in: \emph{Contributions to Applied Mechanics (Reissner Anniversary Volume)}, Edwards Brothers, Ann Arbor, 1949, 333--340.

\bibitem{GutmanFengYu} I. Gutman, L. Feng and G. Yu, Degree resistance distance of unicyclic graphs, \emph{Trans. Comb.} 1 (2012), 27--40.

\bibitem{GutmanMohar} I. Gutman and B. Mohar, The quasi-Wiener and the Kirchhoff indices coincide, \emph{J. Chem. Inf. Comput. Sci.} 36 (1996), 982--985.

\bibitem{KemenySnell} J. G. Kemeny and J. L. Snell, \emph{Finite Markov Chains}, Van Nostrand, Princeton, 1960.

\bibitem{KleinRandic} D. J. Klein and M. Randi\'c, Resistance distance, \emph{J. Math. Chem.} 12 (1993), 81--95.

\bibitem{LeveneLoizou} M. Levene and G. Loizou, Kemeny's constant and the random surfer, \emph{Amer. Math. Monthly} 109 (2002), 741--745.

\bibitem{Tetali} P. Tetali, Random walks and the effective resistance of networks, \emph{J. Theoret. Probab.} 4 (1991), 101--109.

\end{thebibliography}

\end{document}
```
