# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## P-27\_accepted\_abstract.docx

[Open the file](inputs/P-27_accepted_abstract.docx) · Word document, 37 KB

#### Southeastern Animal Genetics Conference 2026

Abstract submission record

| **Abstract number**   | P-27                                                                                                 |
|-----------------------|------------------------------------------------------------------------------------------------------|
| **Session**           | Poster Session 2: Small Ruminant and Companion Animal Genetics                                       |
| **Presentation**      | Wednesday 15 July 2026, 4:00 to 6:00 pm (presenter at board)                                         |
| **Status**            | ACCEPTED, poster, 10 April 2026                                                                      |
| **Submitted**         | 13 February 2026                                                                                     |
| **Title**             | Frequency of the PRNP S146 and K222 alleles in seven goat breeds from Tennessee, Georgia and Alabama |
| **Authors**           | Anita Black, Arjun OBrien, Reggie Kelly, Martha Kennedy                                              |
| **Presenting author** | Anita Black, ablack@waldenridgegenetics.com                                                          |
| **Affiliation**       | Walden Ridge Animal Genetics, Chattanooga, TN                                                        |
| **Keywords**          | goat; PRNP; scrapie; allele frequency; resistance                                                    |

##### Abstract

The S146 and K222 alleles of the caprine prion protein gene (PRNP) are associated with strong resistance to classical scrapie, but there is little information on how common they are in goat herds of the southeastern United States. We genotyped codons 146 and 222 in registered goats from client and volunteer herds in Tennessee, Georgia and Alabama using 5′ nuclease assays checked against Sanger sequencing. This interim analysis includes 1,120 goats from 48 herds of seven breeds. S146 was most frequent in Boer (13.4%) and Nubian (5.6%), was present at 0.8% to 2.8% in Kiko, Spanish and Myotonic goats, and was not seen in LaMancha or Alpine. K222 was found in all seven breeds and was most frequent in the dairy breeds Alpine (12.5%; one herd, n = 20) and LaMancha (8.5%). Overall, 168 goats (15.0%) carried at least one of the two alleles, and 36 of 48 herds had at least one carrier. Both alleles are present in regional herds at frequencies that would allow selection without bringing in outside stock in most breeds. Sampling is continuing and final results will be presented.

Word count: 184 (limit 250)

##### Author disclosure

All authors are employees of Walden Ridge Animal Genetics, which sells PRNP genotyping to goat owners.

## PRNP\_goat\_results\_FINAL\_2026-04-24.xlsx

[Open the file](inputs/PRNP_goat_results_FINAL_2026-04-24.xlsx) · Excel workbook, 18 KB

**Sheet: README**

| Project | PRNP-GOAT-25: survey of PRNP codons 146 and 222 in registered goats, TN / GA / AL |
|---|---|
| Freeze | FINAL, 24 Apr 2026. Replaces the interim freeze of 2 Feb 2026 (48 herds, 1,120 goats) used for the conference abstract. |
| Prepared by | Arjun OBrien |
| Animals | 1,269 goats, 54 herds, 7 breeds. Every animal here has a call at both codons, so n is the same for both sites. See QC\_flow. |
| Breed codes | BOE Boer; KIK Kiko; SPN Spanish; MYO Myotonic (Tennessee fainting); NUB Nubian; LMN LaMancha; ALP Alpine. Each herd was sampled for one breed only. |
| Alleles | Codon 146: N (reference) / S, c.437A&gt;G. Codon 222: Q (reference) / K, c.664C&gt;A. Frequencies are for the S146 and K222 alleles. |
| Carrier | Animal with at least one S146 or K222 allele. Compound heterozygotes (N/S at 146 and Q/K at 222) count once. |
| CIs | 95% Wilson intervals on the effective sample size (n / design effect), so that clustering of animals within herds is allowed for. Within-herd correlation: S146 0.058, K222 0.018, carrier status 0.094. |
| hwe\_p | Exact test, animals pooled across herds within breed. NA = allele not seen. 12 tests run; Bonferroni threshold 0.0042. |
| Herd IDs | Project codes in order of receipt. Not for publication, see methods notes. |

**Sheet: QC\_flow**

| step | animals | remaining |
|---|---|---|
| Samples received | 1331 | 1331 |
| Not registered, or registered as crossbred | -34 | 1297 |
| Duplicate sample of the same animal | -7 | 1290 |
| DNA failed QC (&lt; 2 ng/uL or inhibited) after one re-extraction | -12 | 1278 |
| No call at one or both codons after one repeat | -9 | 1269 |
| In final data set |   | 1269 |

**Sheet: Breed\_summary**

| breed | breed\_name | herds | herds\_TN | herds\_GA | herds\_AL | goats | min\_per\_herd | max\_per\_herd | breeding\_bucks | does | kids\_under\_12mo |
|---|---|---|---|---|---|---|---|---|---|---|---|
| BOE | Boer | 14 | 5 | 4 | 5 | 351 | 11 | 38 | 32 | 256 | 63 |
| KIK | Kiko | 10 | 5 | 5 | 0 | 263 | 12 | 36 | 27 | 183 | 53 |
| SPN | Spanish | 6 | 3 | 0 | 3 | 130 | 15 | 25 | 15 | 83 | 32 |
| MYO | Myotonic | 8 | 4 | 2 | 2 | 179 | 12 | 32 | 23 | 123 | 33 |
| NUB | Nubian | 7 | 5 | 0 | 2 | 162 | 13 | 32 | 18 | 110 | 34 |
| LMN | LaMancha | 5 | 1 | 3 | 1 | 88 | 14 | 22 | 9 | 62 | 17 |
| ALP | Alpine | 4 | 3 | 1 | 0 | 96 | 20 | 28 | 12 | 65 | 19 |
| All |   | 54 | 26 | 15 | 13 | 1269 | 11 | 38 | 136 | 882 | 251 |

**Sheet: Allele\_freq**

| allele | breed | n\_goats | hom\_ref | het | hom\_alt | allele\_count | freq | ci95\_lo | ci95\_hi | design\_effect | hwe\_p |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S146 | BOE | 351 | 269 | 70 | 12 | 94 | 0.1339 | 0.0905 | 0.1938 | 4.19 | 0.018 |
| S146 | KIK | 263 | 248 | 15 | 0 | 15 | 0.0285 | 0.0105 | 0.0749 | 4.25 | 1 |
| S146 | SPN | 130 | 123 | 7 | 0 | 7 | 0.0269 | 0.0074 | 0.0932 | 3.52 | 1 |
| S146 | MYO | 179 | 176 | 3 | 0 | 3 | 0.0084 | 0.0013 | 0.0536 | 3.76 | 1 |
| S146 | NUB | 162 | 145 | 16 | 1 | 18 | 0.0556 | 0.0232 | 0.1271 | 3.89 | 0.3931 |
| S146 | LMN | 88 | 88 | 0 | 0 | 0 | 0 | 0 | 0.0623 | 3.04 | NA |
| S146 | ALP | 96 | 96 | 0 | 0 | 0 | 0 | 0 | 0.0698 | 3.75 | NA |
| K222 | BOE | 351 | 346 | 5 | 0 | 5 | 0.0071 | 0.0022 | 0.0226 | 1.98 | 1 |
| K222 | KIK | 263 | 254 | 9 | 0 | 9 | 0.0171 | 0.007 | 0.0411 | 2 | 1 |
| K222 | SPN | 130 | 122 | 8 | 0 | 8 | 0.0308 | 0.0127 | 0.0729 | 1.78 | 1 |
| K222 | MYO | 179 | 175 | 4 | 0 | 4 | 0.0112 | 0.0032 | 0.0382 | 1.85 | 1 |
| K222 | NUB | 162 | 153 | 9 | 0 | 9 | 0.0278 | 0.0117 | 0.0646 | 1.89 | 1 |
| K222 | LMN | 88 | 74 | 13 | 1 | 15 | 0.0852 | 0.0458 | 0.1531 | 1.63 | 0.4785 |
| K222 | ALP | 96 | 84 | 12 | 0 | 12 | 0.0625 | 0.0298 | 0.1264 | 1.85 | 1 |
| hom\_ref = N/N or Q/Q; het = N/S or Q/K; hom\_alt = S/S or K/K. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Two\_site\_genotypes**

| breed | n\_goats | NN\_QQ (no resistance allele) | NS\_QQ | SS\_QQ | NN\_QK | NN\_KK | NS\_QK (compound het) | carriers | carrier\_freq | ci95\_lo | ci95\_hi |
|---|---|---|---|---|---|---|---|---|---|---|---|
| BOE | 351 | 265 | 69 | 12 | 4 | 0 | 1 | 86 | 0.245 | 0.1709 | 0.3382 |
| KIK | 263 | 239 | 15 | 0 | 9 | 0 | 0 | 24 | 0.0913 | 0.0442 | 0.1791 |
| SPN | 130 | 117 | 5 | 0 | 6 | 0 | 2 | 13 | 0.1 | 0.041 | 0.2242 |
| MYO | 179 | 172 | 3 | 0 | 4 | 0 | 0 | 7 | 0.0391 | 0.0114 | 0.126 |
| NUB | 162 | 136 | 16 | 1 | 9 | 0 | 0 | 26 | 0.1605 | 0.0832 | 0.2871 |
| LMN | 88 | 74 | 0 | 0 | 13 | 1 | 0 | 14 | 0.1591 | 0.0719 | 0.3161 |
| ALP | 96 | 84 | 0 | 0 | 12 | 0 | 0 | 12 | 0.125 | 0.0484 | 0.2865 |
| All | 1269 | 1087 | 108 | 13 | 57 | 1 | 3 | 182 | 0.1434 |   |   |
| No animal was S/S with Q/K, N/S with K/K, or S/S with K/K. |   |   |   |   |   |   |   |   |   |   |   |
| Phase: the 3 compound heterozygotes were resolved by allele-specific PCR and sequencing. All 3 carry S146 and K222 on opposite chromosomes (in trans). |   |   |   |   |   |   |   |   |   |   |   |
| No pooled CI is given for All because breeds were not sampled in proportion to the regional population. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Bucks**

| breed | n\_bucks | NN\_QQ (no resistance allele) | NS\_QQ | SS\_QQ | NN\_QK | NN\_KK | NS\_QK (compound het) | carriers | carrier\_freq | herds\_with\_bucks\_tested | herds\_with\_carrier\_buck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| BOE | 32 | 26 | 4 | 1 | 1 | 0 | 0 | 6 | 0.1875 | 14 | 6 |
| KIK | 27 | 22 | 4 | 0 | 1 | 0 | 0 | 5 | 0.1852 | 10 | 4 |
| SPN | 15 | 11 | 3 | 0 | 1 | 0 | 0 | 4 | 0.2667 | 6 | 3 |
| MYO | 23 | 22 | 0 | 0 | 1 | 0 | 0 | 1 | 0.0435 | 8 | 1 |
| NUB | 18 | 16 | 0 | 0 | 2 | 0 | 0 | 2 | 0.1111 | 7 | 2 |
| LMN | 9 | 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 0 |
| ALP | 12 | 10 | 0 | 0 | 2 | 0 | 0 | 2 | 0.1667 | 4 | 2 |
| All | 136 | 116 | 11 | 1 | 8 | 0 | 0 | 20 | 0.1471 | 54 | 18 |
| Breeding bucks = intact males 12 months or older in use or kept for use in the herd. They are a subset of the animals in Two\_site\_genotypes. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Breed\_test**

| allele | test | permutations | p |
|---|---|---|---|
| S146 | Allele frequency equal across 7 breeds; herds permuted among breeds | 10000 | 0.0023 |
| K222 | Allele frequency equal across 7 breeds; herds permuted among breeds | 10000 | 0.0015 |

**Sheet: Herd\_table**

| herd | received | state | breed | n\_goats | bucks | S146\_count | S146\_freq | K222\_count | K222\_freq | carriers |
|---|---|---|---|---|---|---|---|---|---|---|
| H01 | 2025-09-15 | TN | SPN | 24 | 2 | 0 | 0 | 0 | 0 | 0 |
| H02 | 2025-09-17 | GA | MYO | 27 | 4 | 0 | 0 | 0 | 0 | 0 |
| H03 | 2025-09-19 | GA | KIK | 12 | 2 | 0 | 0 | 0 | 0 | 0 |
| H04 | 2025-09-23 | GA | KIK | 16 | 1 | 0 | 0 | 3 | 0.0938 | 3 |
| H05 | 2025-09-26 | TN | NUB | 13 | 2 | 0 | 0 | 0 | 0 | 0 |
| H06 | 2025-09-29 | GA | KIK | 35 | 2 | 4 | 0.0571 | 6 | 0.0857 | 10 |
| H07 | 2025-10-02 | TN | LMN | 16 | 1 | 0 | 0 | 3 | 0.0938 | 3 |
| H08 | 2025-10-03 | TN | MYO | 21 | 1 | 0 | 0 | 0 | 0 | 0 |
| H09 | 2025-10-07 | GA | LMN | 14 | 1 | 0 | 0 | 3 | 0.1071 | 3 |
| H10 | 2025-10-10 | GA | MYO | 27 | 1 | 2 | 0.037 | 0 | 0 | 2 |
| H11 | 2025-10-13 | TN | NUB | 21 | 3 | 3 | 0.0714 | 1 | 0.0238 | 3 |
| H12 | 2025-10-16 | TN | ALP | 20 | 1 | 0 | 0 | 5 | 0.125 | 5 |
| H13 | 2025-10-17 | AL | LMN | 21 | 3 | 0 | 0 | 4 | 0.0952 | 3 |
| H14 | 2025-10-22 | TN | BOE | 18 | 2 | 1 | 0.0278 | 0 | 0 | 1 |
| H15 | 2025-10-24 | TN | SPN | 15 | 3 | 5 | 0.1667 | 1 | 0.0333 | 5 |
| H16 | 2025-10-28 | TN | KIK | 29 | 4 | 0 | 0 | 0 | 0 | 0 |
| H17 | 2025-10-30 | AL | SPN | 24 | 2 | 0 | 0 | 3 | 0.0625 | 3 |
| H18 | 2025-10-31 | GA | LMN | 22 | 3 | 0 | 0 | 4 | 0.0909 | 4 |
| H19 | 2025-11-05 | AL | NUB | 15 | 2 | 3 | 0.1 | 0 | 0 | 3 |
| H20 | 2025-11-07 | AL | NUB | 32 | 2 | 7 | 0.1094 | 0 | 0 | 7 |
| H21 | 2025-11-11 | TN | MYO | 32 | 4 | 0 | 0 | 0 | 0 | 0 |
| H22 | 2025-11-14 | AL | SPN | 24 | 2 | 0 | 0 | 0 | 0 | 0 |
| H23 | 2025-11-17 | AL | BOE | 11 | 1 | 6 | 0.2727 | 2 | 0.0909 | 6 |
| H24 | 2025-11-20 | TN | NUB | 30 | 4 | 4 | 0.0667 | 4 | 0.0667 | 8 |
| H25 | 2025-11-21 | AL | BOE | 27 | 4 | 5 | 0.0926 | 0 | 0 | 5 |
| H26 | 2025-11-25 | TN | KIK | 34 | 1 | 1 | 0.0147 | 0 | 0 | 1 |
| H27 | 2025-11-28 | TN | BOE | 38 | 3 | 13 | 0.1711 | 0 | 0 | 12 |
| H28 | 2025-12-01 | AL | BOE | 37 | 1 | 23 | 0.3108 | 3 | 0.0405 | 21 |
| H29 | 2025-12-04 | TN | BOE | 27 | 1 | 16 | 0.2963 | 0 | 0 | 14 |
| H30 | 2025-12-05 | TN | KIK | 24 | 5 | 0 | 0 | 0 | 0 | 0 |
| H31 | 2025-12-10 | TN | NUB | 32 | 4 | 1 | 0.0156 | 4 | 0.0625 | 5 |
| H32 | 2025-12-12 | TN | MYO | 22 | 2 | 0 | 0 | 1 | 0.0227 | 1 |
| H33 | 2025-12-15 | GA | BOE | 12 | 1 | 2 | 0.0833 | 0 | 0 | 2 |
| H34 | 2025-12-18 | AL | MYO | 12 | 5 | 0 | 0 | 0 | 0 | 0 |
| H35 | 2025-12-19 | AL | BOE | 21 | 1 | 4 | 0.0952 | 0 | 0 | 4 |
| H36 | 2025-12-24 | TN | MYO | 26 | 1 | 0 | 0 | 3 | 0.0577 | 3 |
| H37 | 2025-12-26 | AL | BOE | 22 | 4 | 0 | 0 | 0 | 0 | 0 |
| H38 | 2025-12-30 | GA | BOE | 32 | 1 | 3 | 0.0469 | 0 | 0 | 3 |
| H39 | 2026-01-02 | AL | MYO | 12 | 5 | 1 | 0.0417 | 0 | 0 | 1 |
| H40 | 2026-01-05 | GA | BOE | 27 | 1 | 6 | 0.1111 | 0 | 0 | 4 |
| H41 | 2026-01-07 | GA | LMN | 15 | 1 | 0 | 0 | 1 | 0.0333 | 1 |
| H42 | 2026-01-09 | TN | BOE | 13 | 4 | 4 | 0.1538 | 0 | 0 | 4 |
| H43 | 2026-01-13 | TN | NUB | 19 | 1 | 0 | 0 | 0 | 0 | 0 |
| H44 | 2026-01-16 | TN | BOE | 32 | 4 | 8 | 0.125 | 0 | 0 | 7 |
| H45 | 2026-01-19 | GA | KIK | 36 | 4 | 4 | 0.0556 | 0 | 0 | 4 |
| H46 | 2026-01-22 | GA | BOE | 34 | 4 | 3 | 0.0441 | 0 | 0 | 3 |
| H47 | 2026-01-23 | GA | KIK | 29 | 2 | 3 | 0.0517 | 0 | 0 | 3 |
| H48 | 2026-01-28 | AL | SPN | 18 | 3 | 0 | 0 | 1 | 0.0278 | 1 |
| H49 | 2026-02-17 | TN | KIK | 19 | 5 | 2 | 0.0526 | 0 | 0 | 2 |
| H50 | 2026-02-24 | TN | ALP | 25 | 4 | 0 | 0 | 1 | 0.02 | 1 |
| H51 | 2026-03-03 | GA | ALP | 28 | 3 | 0 | 0 | 5 | 0.0893 | 5 |
| H52 | 2026-03-05 | TN | ALP | 23 | 4 | 0 | 0 | 1 | 0.0217 | 1 |
| H53 | 2026-03-12 | TN | KIK | 29 | 1 | 1 | 0.0172 | 0 | 0 | 1 |
| H54 | 2026-03-19 | TN | SPN | 25 | 3 | 2 | 0.04 | 3 | 0.06 | 4 |

**Sheet: Validation**

| codon | genotype (Sanger) | assay hom\_ref | assay het | assay hom\_alt | total |
|---|---|---|---|---|---|
| 146 | N/N | 132 | 0 | 0 | 132 |
| 146 | N/S | 1 | 42 | 0 | 43 |
| 146 | S/S | 0 | 0 | 13 | 13 |
| 222 | Q/Q | 150 | 0 | 0 | 150 |
| 222 | Q/K | 0 | 37 | 0 | 37 |
| 222 | K/K | 0 | 0 | 1 | 1 |
| 188 animals sequenced across the PRNP coding region. Set chosen to include every S/S, K/K and compound heterozygote plus a random draw of the rest. |   |   |   |   |   |
| The one mismatch (Boer, N/S called N/N) carries c.428A&gt;G (H143R) under the codon 146 probe. Found November 2025: the probe was changed to a degenerate base at that position, all codon 146 plates run up to then were repeated, and the animal now calls N/S. It is N/S in this file. |   |   |   |   |   |

## PRNP\_methods\_and\_text\_notes.docx

[Open the file](inputs/PRNP_methods_and_text_notes.docx) · Word document, 38 KB

#### PRNP-GOAT-25: methods and text notes

A. Black, 19 May 2026. Working notes for the poster and, later, the paper. Numbers are in Arjun’s final results file, not here.

##### Why we did it

- Classical scrapie in goats is a regulated disease and a barrier to trade. In sheep, breeding for PRNP genotype has been a main control tool. Goats need their own alleles because the sheep codon 171 marker does not apply to them.

- S146 and K222 are the two goat alleles with the best evidence for resistance to classical scrapie (refs 1 to 4). One copy already has a large effect in challenge studies (refs 1, 2).

- Producers here ask us whether they can select for these alleles with the animals they already own. We could not find frequency data for herds in TN, GA and AL.

##### Animals and samples

- Registered goats, seven breeds, one breed sampled per herd. Herds were clients of the lab or answered a notice from the Tri-State Goat Producers Association. This is a convenience sample.

- Samples received 15 September 2025 to 19 March 2026. Owners or their veterinarians sent ear notch tissue or blood cards. Joyce Tidwell, DVM, collected at 17 of the herds.

- Owners were asked to send all breeding bucks plus a spread of does and kids, with no more than two kids from any litter. Pedigrees were not used in the analysis, so some sampled animals are related.

- No scrapie testing was done and no herd had a known scrapie history. This study says nothing about disease status.

##### Genotyping

- DNA by magnetic bead extraction, normalised to 5 ng/µL.

- Two 5′ nuclease (TaqMan) allelic discrimination assays designed in house: codon 146, c.437A\>G, p.Asn146Ser (N146S); codon 222, c.664C\>A, p.Gln222Lys (Q222K). Numbering is from the A of the start codon of caprine PRNP (chromosome 13).

- 5 µL reactions, 384-well plates, 40 cycles, endpoint read. Each plate had two no-template controls and sequenced controls for each available genotype.

- Validation: Sanger sequencing of the full 771 bp coding region in 188 animals. Reggie’s probe fix for c.428A\>G is described on the Validation tab. Calls in the final file are after the fix.

##### Statistics (Arjun)

- Allele frequency by breed by gene counting. 95% CIs are Wilson intervals on an effective sample size that allows for clustering within herds.

- Exact test for Hardy-Weinberg proportions within breed (ref 5), animals pooled across herds.

- Difference among breeds: permutation test, 10,000 permutations, herds (not animals) permuted among breeds.

- R 4.5.

##### Statements we have to carry

- Disclosure: all authors are employees of Walden Ridge Animal Genetics, which sells PRNP genotyping to goat owners.

- Funding: Tri-State Goat Producers Association, research grant 2025-04. The association had no part in the analysis.

- Animal care: sampling protocol WR-AC-2025-03, approved 22 August 2025. Written owner consent for every herd.

- Owner consent covers publication by breed and by state. It does not cover individual herds, so no herd codes or herd-by-herd listings in anything public.

- Thanks to: the participating owners; Joyce Tidwell, DVM (sample collection); Leilani West (DNA extraction).

##### References

1\. White SN, Reynolds JO, Waldron DF, Schneider DA, O’Rourke KI. Extended scrapie incubation time in goats singly heterozygous for PRNP S146 or K222. Gene. 2012;501(1):49-51. *\[challenge study, one copy\]*

2\. Cinar MU, Schneider DA, Waldron DF, O’Rourke KI, White SN. Goats singly heterozygous for PRNP S146 or K222 orally inoculated with classical scrapie at birth show no disease at ages well beyond 6 years. Vet J. 2018;233:19-24. *\[long follow-up, one copy\]*

3\. EFSA Panel on Biological Hazards (BIOHAZ). Genetic resistance to transmissible spongiform encephalopathies (TSE) in goats. EFSA J. 2017;15(8):4962. *\[weight of evidence across alleles\]*

4\. Goldmann W. PrP genetics in ruminant transmissible spongiform encephalopathies. Vet Res. 2008;39(4):30. *\[review, sheep and goats\]*

5\. Wigginton JE, Cutler DJ, Abecasis GR. A note on exact tests of Hardy-Weinberg equilibrium. Am J Hum Genet. 2005;76(5):887-893. *\[HWE method\]*

## SEAGC2026\_poster\_instructions.pdf

[Open the file](inputs/SEAGC2026_poster_instructions.pdf) · PDF, 4 KB

```
--- page 1 of 2 ---
Southeastern Animal Genetics Conference 2026
Instructions for poster presenters
14 to 16 July 2026, Athens, Georgia. Version 2, issued 4 May 2026.
Size and file
Landscape, 48 in wide by 36 in high. Boards are 8 ft by 4 ft. The conference prints all posters,
so the page size of the PDF must be exactly 48 x 36 in. Keep text and figures at least 1 in from
the edge.
Upload one PDF, 20 MB or less, fonts embedded, named
AbstractNumber_PresenterLastName.pdf (for example P-03_Garza.pdf). Photographs and
other raster images at 150 dpi or better at print size. White or very light background.
Upload closes Friday 26 June 2026, 5:00 pm Eastern. We cannot print files received later.
What must be on the poster
•
Abstract number in the top left or top right corner.
•
Title and author list exactly as accepted. Underline the presenting author. Give affiliations
and a contact email.
•
Background or objective, methods, results and conclusions. Do not reprint the abstract.
•
Sample sizes with every frequency or percentage, and a measure of uncertainty with every
estimate in the main figure.
•
Disclosure of interests, funding source, and animal care or ethics statement.
•
References, no more than six.
Updated results
Results may be updated from the accepted abstract. If sample size or any main result has
changed, say so briefly on the poster.
Type size and length
Element
Smallest size
Title
80 pt
Authors and affiliation
40 pt
Section headings
44 pt
Body text
28 pt
Tables, captions, axis titles and labels, legends
24 pt
References, acknowledgments, disclosures
18 pt
No more than 700 words of body text. The title block, tables, figure captions, references and
statements do not count.
Figures and tables
Number them and give each a caption that can be read without the body text. Do not rely on
red against green, or on color alone, to separate groups. Gene symbols in italics.

--- page 2 of 2 ---
At the conference
Posters go up from noon on the first day. Presenters stand at their boards for their own
session. Pins are supplied. Poster Session 1 is Tuesday 14 July and Poster Session 2 is
Wednesday 15 July, both 4:00 to 6:00 pm.
Questions: Larry Taylor, Poster Coordinator, posters@seanimalgenetics.org
```

## WRAG\_logo.png

[Open the file](inputs/WRAG_logo.png) · picture, 42 KB

Picture, 2400 x 590 pixels (42 KB).
