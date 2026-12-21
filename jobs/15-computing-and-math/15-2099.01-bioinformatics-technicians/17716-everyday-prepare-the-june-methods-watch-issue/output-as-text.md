# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Methods\_Watch\_2026-06.docx

[Open the file](output/Methods_Watch_2026-06.docx) · Word document, 40 KB

No. 17 \| 22 June 2026 \| Genomic Data, Tree Improvement, Dorcheat Timber Company, Shreveport

#### This month in short

- Our low-pass pilot genotypes must be redone. A LoPhase fault affects about 40% of the genome in all 1,144 trees. Please do not use those files until then. It takes about a week. Array data are fine.

- SwapCheck, our sample identity check, loses support on 31 December. We will replace it this fall.

- Two new tests: CrossCaster, to rank possible crosses, and PedWeave, to check all 31,400 trees' parents.

- AI has not yet been shown to beat our present method for predicting tree performance.

#### Affects what we run now

##### LoPhase 2.4.0 Act (new)

LoPhase fills in the missing genotypes in our low-pass pilot. Run with a genetic map, versions 2.1.0 to 2.3.2 go wrong past 1.07 billion bases on a chromosome and give no warning. We run 2.3.0 with a map, and all 12 loblolly chromosomes are longer than that, so LP01 to LP03 are all affected. In spruce, accuracy in that part was 0.79 instead of 0.88 (1.0 is perfect). We have not measured our own loss yet.

The old files cannot be repaired, but we kept the reads. From today Joshua will impute all three batches again with 2.4.0 (about six days of computing, with --k 30 and --out-vcf to keep our old settings) and check old and new against the array. Lauren will then rerun any breeding values made from the pilot. LP04 will be run the same way. The report stays due in September. This replaces last month's advice to stay on 2.3.0.

*Release notes, GitHub, 3 June 2026. Licence MIT.*

##### SwapCheck Act (new)

SwapCheck looks for swapped samples in every plate and low-pass batch. It gets no fixes after 31 December, though our copy will keep working. The authors suggest TwinTag, which reads our marker panel files and, like SwapCheck, found all 24 swaps planted in 960 barley samples. Its scores need new cut-offs, so from October Cheyenne will run both on LP01 to LP03, and we switch by year end.

*Notice, GitHub, 27 May 2026. Licence MIT (both tools).*

#### Worth a test

##### CrossCaster 1.0 Test (new)

Breeding values say what each parent passes on. CrossCaster also estimates how two parents combine, and ranks crosses nobody has made yet. In 62 loblolly families its predictions for volume improved from 0.41 to 0.52 (1.0 is perfect). The 43% gain in the abstract is eucalyptus. Straightness and rust barely moved. It helps only where a cross is repeated by control pollination or cloning, not with open-pollinated seed. It also needs many families: with 20 there was no gain. FS-2018 has 84, so Lauren will test it there with Paul, once we confirm the parents have marker data, and report in August.

*Journal of Forest Genomics, 2 June 2026. Licence GPL-3.*

##### PedWeave 3.2.0 Test (was Watch)

Rebuilds family trees from markers and can find pollen parents from another orchard block, which our present method cannot. The 20,000-tree limit is gone. The authors ran 30,000 in 6.4 hours on a machine like ours; our present check takes five working days. It is little tested on open-pollinated families, so Joshua will start with OP-2022, where 900 trees have known parents, then run all 31,400 and report in August.

*Release notes, GitHub, 8 June 2026. Licence GPL-3.*

##### Hapstack 0.9.2 Test (under way)

Cheyenne needs this version: earlier ones stop on chromosomes as long as ours. Report still due in July.

*Release notes, GitHub, 1 June 2026. Licence MIT.*

##### Low-pass sequencing in place of the 50K array Test (under way)

In 1,050 slash pines, 0.5x sequencing predicted as well as the array (volume 0.38 against 0.39, rust 0.44 for both) at \$25 a tree against \$34, before staff and computing. At 0.25x it was clearly worse. The study used LoPhase with the fault above, so low-pass may really do slightly better. We keep the array until our own pilot reports. Imputing more trees at once helped, so after LP04 we will try all four batches together.

*Journal of Forest Genomics, 9 June 2026. Licence CC BY (paper).*

#### Keeping an eye on

##### SylvaLM Watch

An AI model that judges which DNA variants matter. It now has conifers in its training and a size that fits our GPU, the two things we were waiting for. But on conifer variants that size scored 0.70, and a simple conservation score 0.73 (0.5 is chance). We will wait for the version trained on nine conifers.

*Preprint version 2, bioRxiv, 5 June 2026. Licence Apache-2.0.*

#### Asked at the last meeting

**Carl: has anyone shown AI beats what we do now for predicting tree performance?** No. SiteFormer (preprint, 28 May 2026) beat the standard type of model in maize (0.62 against 0.55), but not in loblolly pine (0.34 against 0.36, no real difference). In maize it needed about 15,000 records to pull ahead; FS-2018 has 4,050 trees. Status: Watch (new).

**Paul: is there anything that tells me which two to cross?** Yes: CrossCaster, above, once we have tested it on our own trees. Status: Test (new).

**Marilyn: could we upload slash pine reads to HarvestCloud?** No. It covers maize, soybean, cotton, cattle and swine (vendor newsletter, 26 May 2026). A pine panel would need 500 trees at 15x, and our reads cannot leave company servers without an agreement from Legal. The slash pine study above needed no panel, so in-house looks better once our slash pine assembly arrives in November.

#### Also noted

- A 96-SNP panel found 5% of ramets mislabeled in two longleaf orchards (Tree Seed Science, 12 June).

- The fusiform rust fungus now has a full public genome (Fungal Genome Resources, 1 June).

- Gulf States Forest Genomics Workshop: Hattiesburg, 14 to 16 October. Posters due 14 August.

#### Watch list changes

| **ID** | **Item**    | **Was** | **Now** | **Why**                                          |
|--------|-------------|---------|---------|--------------------------------------------------|
| MW-009 | TaxaSieve   | Watch   | Closed  | No news for 12 months                            |
| MW-011 | SylvaLM     | Watch   | Watch   | Must now beat the conservation score in conifers |
| MW-014 | RootGraph   | Watch   | Watch   | Size solved in wheat. We need more pine genomes  |
| MW-017 | SkimCaller  | Watch   | Watch   | Code now open, but not yet the trained weights   |
| MW-020 | PedWeave    | Watch   | Test    | Can now take all 31,400 trees                    |
| MW-025 | LoPhase     | \-      | Act     | New. Upgrade and impute LP01 to LP03 again       |
| MW-026 | SwapCheck   | \-      | Act     | New. Support ends 31 December                    |
| MW-027 | CrossCaster | \-      | Test    | New. Worked in loblolly, and we have FS-2018     |
| MW-028 | SiteFormer  | \-      | Watch   | New. Needs a clear gain in trees                 |

All other open items were checked and their status is unchanged. Alan: brickzip is still not final.

Alerts from 16 May to 12 June 2026: 47 received, 6 duplicates merged, 41 different items, 9 written up (counting the answers to questions, not the items under Also noted). Full list and notes are in methods_watchlist_2026-06.xlsx on the group drive. Prepared by Joshua Baker. Next issue 20 July.

## methods\_watchlist\_2026-06.xlsx

[Open the file](output/methods_watchlist_2026-06.xlsx) · Excel workbook, 19 KB

**Sheet: Watch list**

| ID | Item | What it does | Where it would fit | Licence | Opened | Status | Waiting for / next step | Who | Last news | Last reviewed | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| MW-001 | Cloud notebooks for breeders | Hosted notebooks for trial data | Reporting | Subscription | 2025-02-17 | Closed | - | Alan | 2025-02-10 | 2025-06-16 | Trial data may not leave company servers. Closed. |
| MW-002 | gzipx | Multi-thread gzip replacement | Storage | BSD-3 | 2025-02-17 | Closed | - | Alan | 2025-03-04 | 2025-05-19 | Adopted on the transfer node. |
| MW-003 | PlotPeeler | Cluster plots for array calls | Array genotyping | MIT | 2025-02-17 | Closed | - | Cheyenne | 2025-04-08 | 2025-07-21 | Tested. Vendor software already does this well enough. |
| MW-004 | SoyImputer | Imputation from soybean panel | Imputation | GPL-3 | 2025-03-17 | Closed | - | Joe | 2025-03-11 | 2025-04-21 | Tied to one soybean panel. No use for pine. |
| MW-005 | NeedleNet | Needle disease scoring from phone photos | Trials | CC BY-NC | 2025-03-17 | Closed | - | Marilyn | 2025-08-20 | 2025-09-22 | Non-commercial licence and no plan to change it. |
| MW-006 | RapidSal | Faster transcript counting | RNA-seq | BSD-3 | 2025-03-17 | Closed | - | Joe | 2025-06-03 | 2025-08-18 | We run RNA-seq twice a year. Salmon is fine. |
| MW-007 | GeneScout conifer | Gene prediction trained on spruce | Annotation | Artistic-2.0 | 2025-04-21 | Closed | - | Joe | 2025-10-14 | 2025-11-17 | Used once for the DTC-Pt1 annotation. Done. |
| MW-008 | VoltAlign | Read alignment on a GPU | Alignment | BSD-3 | 2025-04-21 | Watch | Index support for genomes over 4 Gb | Joshua | 2025-11-06 | 2026-06-22 | Very fast on human data. Index is 32-bit, so our genome will not load. |
| MW-009 | TaxaSieve | Screens reads for fungal and bacterial contamination | Read QC | MIT | 2025-04-21 | Closed | - | Joe | 2025-05-29 | 2026-06-22 | Quiet project. Last commit 29 May 2025. June: no news for 12 months on the issue date. Closed. |
| MW-010 | ScafTide | Scaffolding of very large assemblies | Assembly | GPL-3 | 2025-05-19 | Watch | A release that takes HiFi and Hi-C together | Joshua | 2025-07-14 | 2026-06-22 | Wanted for the slash pine assembly if it arrives unscaffolded. June: no news. Reaches 12 months on 14 July, so it closes with the July issue unless a release appears. |
| MW-011 | SylvaLM | Language model for plant genomes; scores variants and genes | Annotation, variant ranking | Apache-2.0 | 2025-06-16 | Watch | A version that clearly beats the conservation score in conifers and runs on one of our 24 GB cards. One trained on nine conifers is in preparation. | Joshua | 2026-06-05 | 2026-06-22 | First heard of in a conference talk in June 2025. Project page in January 2026 promised a paper this spring. June: preprint v2 (bioRxiv 2026.05.20.728840v2) meets both earlier conditions: three conifers in training, and the 650M size needs 14 GB. But on 310 conifer variants (AUROC) 650M scored 0.70 … |
| MW-012 | Haplotype-based GWAS kit | Tests haplotypes in place of single SNPs | Association | GPL-3 | 2025-06-16 | Closed | - | Lauren | 2025-12-02 | 2026-01-20 | Linkage in our population is too short for it to help. |
| MW-013 | Low-pass sequencing in place of the 50K array | Method, not a tool | Genotyping | n/a | 2025-07-21 | Test | Our own pilot: comparison with the array, report due September 2026. LP01 to LP03 must be imputed again first (MW-025). After LP04, try all four batches in one run. | Cheyenne | 2026-06-09 | 2026-06-22 | Pilot batches LP01 to LP03 done. LP04 goes on the sequencer the week of 6 July. June: published side-by-side found, in slash pine (1,050 trees, J Forest Genomics 14(6):e121, 9 June 2026). 0.5x matched the array: volume 0.38 against 0.39, rust 0.44 for both, \$25 a tree against \$34. They used LoPhase … |
| MW-014 | RootGraph | Pangenome graphs for large genomes | Structural variants | BSD-3 | 2025-08-18 | Watch | More pine assemblies. Two is the minimum (slash pine due November 2026); most of the gain took five. | Joshua | 2026-06-10 | 2026-06-22 | Earlier builds were rice and tomato. We have one pine assembly today. Slash pine assembly is due from the vendor in November 2026. June: size condition met by ten wheat assemblies at 1.3 TB (Plant Genome Methods 8(2):211-226). Scaled to our chr01, we estimate 0.6 TB for two pine assemblies and 1.6 … |
| MW-015 | SeedChip viewer | Browser for array marker positions | Array genotyping | MIT | 2025-09-22 | Closed | - | Cheyenne | 2026-04-02 | 2026-05-18 | Adopted. Running on the lab server since April. |
| MW-016 | brickzip | Lossless FASTQ compression, about 5 times smaller than raw and 40% smaller than gzip | Storage | BSD-3 | 2025-10-20 | Watch | Version 1.0 final with a frozen file format | Alan | 2026-05-30 | 2026-06-22 | rc1 came out 24 April 2026. June: rc2 came out 30 May 2026. Block layout changed, so any file written with rc1 must be rewritten. Do not archive with a release candidate. |
| MW-017 | SkimCaller | Neural network genotype calls from low-pass reads | Genotyping | Apache-2.0 (code); CC BY-NC 4.0 (trained weights) | 2025-11-17 | Watch | Trained weights a company may use (authors hope for end of 2026, no promise), or 200 of our own trees at 20x or more | Cheyenne | 2026-05-22 | 2026-06-22 | Good published results on spruce at 0.5x. Licence is the only thing stopping a test. June: v1.3.0 (22 May 2026) opens the code, but the trained weights (spruce, barley) stay non-commercial, so we still cannot use them. Training our own needs at least 200 trees with low-pass reads and 20x truth … |
| MW-018 | Off-the-shelf pipeline for low-pass | Community Nextflow pipeline | Workflow | MIT | 2025-12-15 | Closed | - | Joshua | 2026-02-18 | 2026-03-16 | Assumes a human reference panel throughout. |
| MW-019 | Hapstack | Phasing from haploid megagametophyte reads | Phasing | MIT | 2026-02-16 | Test | Test on 48 megagametophyte libraries from tree 7-1042, using v0.9.2 or later; Cheyenne reports at the July meeting | Cheyenne | 2026-06-01 | 2026-06-22 | Moved to Test in the May issue. June: v0.9.2 (1 June 2026) reads CSI indexes. Earlier versions stop with "index not found" on chromosomes over 512 Mb, which is all of ours. Phasing results unchanged. |
| MW-020 | PedWeave | Rebuilds pedigrees and finds missing pollen parents | Parentage | GPL-3 | 2026-02-16 | Test | Test on OP-2022 first (900 control-cross trees with both parents known, using --known-parents), then all 31,400 trees. Joshua reports at the August meeting; trial contact Paul. | Joshua | 2026-06-08 | 2026-06-22 | 3.1 stopped at 20,000 individuals. June: v3.2.0 (8 June 2026) removes the limit. 30,000 individuals took 6.4 hours and 128 GB on 64 cores; 60,000 took 21 hours and 410 GB. 97.1% correct on white spruce control crosses. Little tested on open-pollinated families from orchards with many related … |
| MW-021 | Trial map dashboards | Maps of trial sites with marker summaries | Reporting | MIT | 2026-03-16 | Closed | - | Paul | 2026-03-10 | 2026-04-20 | Paul's team built their own. |
| MW-022 | IsoLoom | Full-length isoforms from long reads | RNA-seq | GPL-3 | 2026-03-16 | Watch | Any use on a genome with introns over 100 kb | Joshua | 2026-03-12 | 2026-06-22 | Pine introns are long. Authors have only tried it on maize. |
| MW-023 | RustFx | Predicts effector genes in rust fungi | Rust resistance | MIT | 2026-05-18 | Watch | A check against effectors proven in the lab | Marilyn | 2026-05-12 | 2026-06-22 | New in May. June: a public genome of the fusiform rust fungus (Fungal Genome Resources 4(6):e33, 1 June 2026) lists 640 candidate effectors. They are predictions, so it is not the check we need. |
| MW-024 | SwiftREML | Sparse solver for single-step GBLUP | Breeding values | MIT | 2026-05-18 | Watch | Multi-trait models | Lauren | 2026-06-11 | 2026-06-22 | New in May. Lauren needs height, volume and rust in one model before it is any use. June: v0.7.1 (11 June 2026) is maintenance only. Multi-trait models still planned for 0.8. |
| MW-025 | LoPhase upgrade to 2.4.0 | Fills in missing genotypes in low-pass data. Already in use. | Low-pass imputation | MIT | 2026-06-22 | Act | (1) Install 2.4.0. (2) Impute LP01, LP02 and LP03 again from the kept BAM files, starting 22 June. (3) Compare old and new with the array beyond 1.07 Gb. (4) Lauren reruns any breeding values made from the pilot. (5) Run LP04 the same way. | Joshua | 2026-06-03 | 2026-06-22 | Issue 412: with --map, versions 2.1.0 to 2.3.2 use the wrong recombination rate beyond 1,073,741,823 bp, with no warning. We run 2.3.0 with --map. All 12 DTC-Pt1 chromosomes are longer, so 8.8 of 21.7 Gb (about 40%) is affected in all 1,144 trees. Spruce test at 0.6x: squared correlation 0.79 with … |
| MW-026 | SwapCheck, replace with TwinTag | Finds swapped and mislabeled samples | Sample identity check | MIT (both) | 2026-06-22 | Act | From October, run TwinTag 1.2 beside SwapCheck on LP01 to LP03, set new cut-offs, and switch before 31 December 2026 | Cheyenne | 2026-05-27 | 2026-06-22 | SwapCheck gets no fixes after 31 December 2026. We run 1.7; 1.9 is the last planned release. Installed copies keep working. TwinTag reads the same marker panel files and takes VCF or BCF, but its match score is on a different scale. On 960 barley samples with 24 planted swaps both found all 24; … |
| MW-027 | CrossCaster | Ranks untested crosses from additive and dominance effects | Breeding values, choice of crosses | GPL-3 | 2026-06-22 | Test | Test on FS-2018 (84 families, 4,050 trees), leaving out one family at a time, additive only against additive plus dominance. First confirm that both parents of each family have marker data. Lauren reports at the August meeting; trial contact Paul. | Lauren | 2026-06-02 | 2026-06-22 | J Forest Genomics 14(6):e118. 62 loblolly families (3,100 trees): volume at age 6 0.41 to 0.52, straightness 0.38 to 0.39, rust 0.47 to 0.48 (standard errors 0.03 to 0.05). The 43% in the abstract is eucalyptus volume. Volume gain was 0.05 with 40 families and none with 20. Little use for … |
| MW-028 | SiteFormer | AI model that predicts performance at new sites from markers and weather | Breeding values | MIT (code and maize weights) | 2026-06-22 | Watch | A clear gain over GBLUP in trees, most likely from data pooled across breeding programs | Joshua | 2026-05-28 | 2026-06-22 | Preprint, bioRxiv 2026.05.28.729951. Maize 0.62 against 0.55 for GBLUP with weather (58,000 records). Loblolly 0.34 against 0.36 (2,900 records, 14 sites, standard error 0.04); starting from the maize weights gave 0.33. Below 10,000 maize records GBLUP was as good or better. Pine model trained on … |

**Sheet: What we run**

| Step | Tool | Version | How we use it | Contact |
|---|---|---|---|---|
| Array genotyping | Axiom Analysis Suite | 5.2 | 50K pine array, 384-well plates. Vendor software on the lab PC. | Cheyenne |
| Read QC | fastp | 0.23.4 | Adapter and quality trimming for all short reads | Joshua |
| Alignment | bwa-mem2 | 2.2.1 | Index of DTC-Pt1 built on the 2 TB node, shared read-only | Joshua |
| BAM handling | samtools | 1.19 | CSI indexes throughout (chromosomes are over the 512 Mb BAI limit) | Joshua |
| Variant calling | bcftools | 1.19 | mpileup and call, split by 50 Mb window | Joshua |
| Array gap filling | Beagle | 5.4 (22Jul22) | Sporadic missing array calls only | Joshua |
| Low-pass imputation | LoPhase | 2.3.0 | No reference panel. --map with Lauren's 2024 consensus map, all other settings at default. VCF output goes straight into Lauren's breeding value script. | Joshua |
| Sample identity check | SwapCheck | 1.7 | Every plate and every low-pass batch, against the 96-marker clone panel | Cheyenne |
| Parentage | sequoia (R) | 2.11 | By orchard block, about 2,000 trees at a time. A full pass takes five working days and cannot see pollen parents from another block. | Joshua |
| Breeding values | ASReml-R | 4.2 | Single-step GBLUP, additive effects only. Commercial licence, two seats. | Lauren |
| RNA-seq | Salmon, DESeq2 | 1.10.1, 1.42 | Twice a year | Joshua |
| Workflow | Nextflow, Apptainer | 24.10, 1.3 | Everything above except the array software | Alan |

**Sheet: Our setup**

| Computing |   |
|---|---|
| What | Detail |
| Standard nodes | 14 nodes, 64 cores and 512 GB each, 7-day job limit |
| Large-memory node | 1 node, 96 cores, 2 TB, 14-day job limit, book through Alan |
| GPU node | 1 node, two cards with 24 GB each |
| Company data | Sequence, marker and trial data stay on company servers. Outside services need a data agreement from Legal first. |
| Licences | We are a commercial user. MIT, BSD, Apache and GPL are fine for in-house work. Academic-only and non-commercial terms are not. |
| Reference genome DTC-Pt1 (loblolly pine) |   |
| Chromosome | Length (Gb) |
| chr01 | 2.061 |
| chr02 | 1.984 |
| chr03 | 1.942 |
| chr04 | 1.897 |
| chr05 | 1.866 |
| chr06 | 1.832 |
| chr07 | 1.801 |
| chr08 | 1.768 |
| chr09 | 1.729 |
| chr10 | 1.672 |
| chr11 | 1.598 |
| chr12 | 1.512 |
| Total | 21.662 |
| Data sets that can be used for tests |   |
| Data set | Detail |
| FS-2018 | Loblolly full-sib trial. 84 families, 4,050 trees, 50K array. Height, volume, form and rust scored at age 6. Contact Paul. |
| OP-2022 | Loblolly open-pollinated progeny. 6,200 trees, 50K array, 900 of them from control crosses with both parents known. Contact Paul. |
| LP01 to LP03 | Low-pass pilot at 0.5x. LP01 384 trees (February 2026), LP02 384 trees (March 2026), LP03 376 trees (May 2026). Same trees on the 50K array. BAM files are kept. Imputing one batch takes about two days. Contact Cheyenne. |
| HC-24 | 24 loblolly parents sequenced at 25x. Contact Joshua. |
| SL-2015 | Slash pine progeny trial, 1,900 trees, array data for 700. Contact Marilyn. |
| Who reads Methods Watch |   |
| Name | Job |
| Carl Wheeler | Director, Tree Improvement |
| Emily Boudreaux | Manager, Genomic Data |
| Lauren Romero | Quantitative geneticist |
| Paul Jimenez | Breeder, loblolly pine |
| Marilyn Garza | Seed orchards, slash and longleaf pine |
| Cheyenne Wright | Genotyping lab lead |
| Alan Ray | Research computing |
| Joe Arnold | Bioinformatics technician, field data (from mid June 2026) |
| Joshua Baker | Bioinformatics technician |

**Sheet: Reader questions**

| Meeting | Asked by | Question | Answered in |
|---|---|---|---|
| 2026-03-19 | Paul | Is there any free software for drawing the orchard pedigree? | No. 15, April |
| 2026-04-23 | Alan | Sequencing files are eating the storage budget. Is anything better than gzip coming? | No. 16, May |
| 2026-04-23 | Marilyn | Can any of these tools tell which rust genes matter? | No. 16, May |
| 2026-05-21 | Carl | Everyone is talking about AI. Has anyone shown it beats what we do now for predicting tree performance? | No. 17, June |
| 2026-05-21 | Paul | Breeding values tell me which parents are good. Is there anything that tells me which two to cross? | No. 17, June |
| 2026-05-21 | Marilyn | A sales rep at the co-op meeting said we could upload low-pass reads to HarvestCloud and get genotypes back the next day. Could we use that for slash pine? | No. 17, June |

**Sheet: Issue log**

| No. | Issue date | Alerts covered | Alerts | Duplicates merged | Different items | Written up | Prepared by |
|---|---|---|---|---|---|---|---|
| 1 | 2025-02-17 | 1 Jan to 14 Feb | 28 | 2 | 26 | 5 | Joe Arnold |
| 2 | 2025-03-17 | 15 Feb to 14 Mar | 31 | 3 | 28 | 6 | Joe Arnold |
| 3 | 2025-04-21 | 15 Mar to 18 Apr | 37 | 4 | 33 | 7 | Joe Arnold |
| 4 | 2025-05-19 | 19 Apr to 16 May | 30 | 2 | 28 | 5 | Joe Arnold |
| 5 | 2025-06-16 | 17 May to 13 Jun | 33 | 3 | 30 | 6 | Joe Arnold |
| 6 | 2025-07-21 | 14 Jun to 18 Jul | 41 | 5 | 36 | 6 | Joe Arnold |
| 7 | 2025-08-18 | 19 Jul to 15 Aug | 29 | 2 | 27 | 5 | Joe Arnold |
| 8 | 2025-09-22 | 16 Aug to 19 Sep | 38 | 3 | 35 | 6 | Joe Arnold |
| 9 | 2025-10-20 | 20 Sep to 17 Oct | 35 | 4 | 31 | 6 | Joe Arnold |
| 10 | 2025-11-17 | 18 Oct to 14 Nov | 36 | 2 | 34 | 7 | Joe Arnold |
| 11 | 2025-12-15 | 15 Nov to 12 Dec | 32 | 3 | 29 | 5 | Joe Arnold |
| 12 | 2026-01-20 | 13 Dec to 16 Jan | 44 | 5 | 39 | 7 | Joe Arnold |
| 13 | 2026-02-16 | 17 Jan to 13 Feb | 34 | 3 | 31 | 6 | Joe Arnold |
| 14 | 2026-03-16 | 14 Feb to 13 Mar | 40 | 4 | 36 | 7 | Joe Arnold |
| 15 | 2026-04-20 | 14 Mar to 17 Apr | 42 | 5 | 37 | 6 | Joe Arnold |
| 16 | 2026-05-18 | 18 Apr to 15 May | 39 | 4 | 35 | 6 | Joe Arnold |
| 17 | 2026-06-22 | 16 May to 12 Jun | 47 | 6 | 41 | 9 | Joshua Baker |

**Sheet: How this works**

| Point | What we do |
|---|---|
| Purpose | Once a month, tell the group what is new in methods and software that could change how we do our work, and what we plan to do about it. |
| Screening | Go through every alert. A preprint and its published paper, or a release and its announcement, are one item; cite the latest version. Most alerts will not matter to us and are only counted. |
| Length | Two pages. Written for a breeder who does not code. Say what it is, what was shown in trees, and what it means for us. |
| Act | Something we run is giving wrong results, is losing support, or has to change. |
| Test | Worth trying on our own data, or being tried now. Name the data set and the person. We have time to start no more than two new tests a month. |
| Watch | Promising, but something has to happen first. Say what. |
| Closed | Adopted, ruled out, or no news for 12 months on the day the issue goes out. |
| Also noted | Good to know, nothing for us to do. One line each, no status and no row in the watch list. |
| Watch list | Update it with every issue. Anything written up as Act, Test or Watch gets a row if it does not have one. All open rows get a new review date, the issue date. Use the next free ID. Do not delete closed rows. |
| Reader questions | Answer the questions from the last meeting in the next issue. A line or two each is enough. |
