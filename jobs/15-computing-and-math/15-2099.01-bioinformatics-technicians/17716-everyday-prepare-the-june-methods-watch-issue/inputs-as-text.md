# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Methods\_Watch\_2026-05.docx

[Open the file](inputs/Methods_Watch_2026-05.docx) · Word document, 38 KB

No. 16 \| 18 May 2026 \| Genomic Data, Tree Improvement, Dorcheat Timber Company, Shreveport

#### This month in short

- Nothing we run needs changing. A small LoPhase update can wait.

- One new test: Hapstack, which works out the two copies of each chromosome from megagametophyte reads. Cheyenne will try it and report in July.

- PedWeave is getting close to the size we need for a full pedigree check, but is not there yet.

#### Affects what we run now

##### LoPhase 2.3.2 No action

LoPhase fills in the missing genotypes in our low-pass pilot. Version 2.3.2 fixes a crash when more than 2,000 samples are run together. We run one batch of up to 384 trees at a time and have never seen it. We are staying on 2.3.0 so that all pilot batches are treated the same way.

*Release notes, GitHub, 28 April 2026. Licence MIT.*

#### Worth a test

##### Hapstack Test (was Watch)

Each pine seed carries a megagametophyte, which holds a single copy of the mother tree's genome. Hapstack uses reads from a few dozen of them to separate the mother's two copies of each chromosome. In a Douglas-fir study, 40 megagametophytes placed 97% of variants on the correct copy, against 81% for the usual approach with reads from needles. We already have 48 libraries from tree 7-1042, so the test costs only staff time. Cheyenne will run it on a standard node and compare the result with the known crosses of that tree.

*Preprint, bioRxiv, 6 May 2026. Licence MIT.*

#### Keeping an eye on

##### SwiftREML Watch (new)

A faster solver for the model Lauren uses to get breeding values. On 40,000 spruce trees it finished in 50 minutes, where standard software took 11 hours, and the breeding values were the same. It handles only one trait at a time. Lauren needs height, volume and rust in one model, so we are waiting for that.

*Preprint, bioRxiv, 4 May 2026. Licence MIT.*

##### PedWeave 3.1 Watch

Rebuilds family trees from markers and can find pollen parents that came from another orchard block, which our present method cannot. It stops at 20,000 trees and we have 31,400. The authors say a larger version is in progress.

*Release notes, GitHub, 29 April 2026. Licence GPL-3.*

#### Asked at the last meeting

**Alan: is anything better than gzip coming for sequencing files?** Yes, probably this year. brickzip makes files about 40% smaller than gzip and gives back exactly the same data. A first release candidate came out on 24 April. The file format can still change, so nothing should be archived with it until 1.0 is final. Status: Watch.

**Marilyn: can any of these tools tell which rust genes matter?** Not reliably. RustFx (preprint, 12 May 2026) lists likely effector genes in rust fungi, but nobody has checked its list against effectors proven in the lab. We have added it to the watch list for that reason. Status: Watch (new).

#### Also noted

- A new SNP set for telling slash pine, loblolly pine and their hybrids apart uses 48 markers and is free to copy (Tree Seed Science, 22 April 2026). Useful if we ever need a cheap check on hybrid seed lots.

- The public southern pine trait database moved to a new address on 1 May. Saved links to the old one will stop working in August (project newsletter, 4 May 2026).

#### Watch list changes

| **ID** | **Item**        | **Was** | **Now** | **Why**                                                |
|--------|-----------------|---------|---------|--------------------------------------------------------|
| MW-015 | SeedChip viewer | Test    | Closed  | Adopted on the lab server                              |
| MW-019 | Hapstack        | Watch   | Test    | Good results in Douglas-fir, and we have the libraries |
| MW-023 | RustFx          | \-      | Watch   | New. Needs a check against proven effectors            |
| MW-024 | SwiftREML       | \-      | Watch   | New. Needs multi-trait models                          |

All other open items were checked and are unchanged.

Alerts from 18 April to 15 May 2026: 39 received, 4 duplicates merged, 35 different items, 6 written up (counting the answers to questions, not the items under Also noted). Full list and notes are in methods_watchlist.xlsx on the group drive. Prepared by Joe Arnold. Next issue 22 June.

## alerts\_2026-05-16\_to\_2026-06-12.csv

[Open the file](inputs/alerts_2026-05-16_to_2026-06-12.csv) · CSV table, 23 KB

| alert\_id | date | source | matched\_search | title | group | reference | licence | text |
|---|---|---|---|---|---|---|---|---|
| MA-2606-01 | 2026-05-18 | bioRxiv alert | low-pass sequencing imputation | Low-pass sequencing as a replacement for a 50K array in slash pine genomic selection | Southern Pine Breeding Program, Ochlockonee University | bioRxiv 2026.05.18.728102 | CC BY (paper) | SNP arrays are the standard for genomic selection in southern pines but are fixed in content. We sequenced 1,050 slash pine trees at 1x, down-sampled to 0.5x and 0.25x, imputed without a reference panel, and compared breeding value prediction with a 50K array on the same trees. Prediction from 0.5x … |
| MA-2606-02 | 2026-05-18 | PubMed alert | deep learning genomics | A single-cell foundation model predicts drug response in patient-derived tumor organoids | Translational Oncology Computing Group, Lakemont Medical School | Computational Oncology Letters 9(5):77 | CC BY-NC | We fine-tuned a transformer trained on 32 million human cells to predict response to 41 compounds in colorectal and pancreatic organoids. Predicted and observed sensitivity agreed better than for gene-panel models. Attention weights point to cell states linked with resistance to platinum drugs. |
| MA-2606-03 | 2026-05-18 | bioRxiv alert | bioinformatics new software | Tumor-only somatic variant calling with population-aware priors | Cancer Informatics Core, Lakemont Medical School | bioRxiv 2026.05.17.727933 | GPL-3 | Without matched normal tissue, rare inherited variants are easily mistaken for somatic ones. We add ancestry-specific allele frequencies to a tumor-only caller and reduce false somatic calls by a third in 212 exomes, most of all in under-represented populations. |
| MA-2606-04 | 2026-05-19 | bioRxiv alert | genomic prediction plants | Genomic prediction of untested crosses using additive and dominance effects in two forest trees (version 2) | Forest Quantitative Genetics Lab, Altamaha State University | bioRxiv 2026.02.11.704418v2 | CC BY (paper); GPL-3 (code) | Breeding values predict what a parent passes on but not how a particular pair of parents will combine. We present CrossCaster, an R package that fits additive and dominance marker effects together and ranks untested crosses by expected family mean. In loblolly pine and hybrid eucalyptus full-sib … |
| MA-2606-05 | 2026-05-19 | PubMed alert | low-pass sequencing imputation | Breed-specific reference panels improve imputation from low-pass sequence in beef cattle | Animal Genomics Section, Flint Hills University | Livestock Genomics 22(5):340-352 | GPL-3 (scripts) | We compared a pooled panel of 3,800 sequenced bulls with breed-specific panels for imputing 0.5x sequence in four beef breeds. Breed-specific panels raised concordance at rare variants from 0.89 to 0.94. Below 150 animals per breed the pooled panel was better. |
| MA-2606-06 | 2026-05-20 | bioRxiv alert | deep learning genomics | SylvaLM: a genomic language model for woody plants | Institute for Computational Botany, Tualatin | bioRxiv 2026.05.20.728840v1 | Apache-2.0 (code and weights) | Genomic language models trained on animals or annual plants transfer poorly to trees. We trained SylvaLM on 41 plant genomes, including three conifers, at two sizes (650 million and 7 billion parameters). SylvaLM improves gene boundary prediction in poplar and oak and separates functional from … |
| MA-2606-07 | 2026-05-20 | bioRxiv alert | plant pangenome | A pangenome of 120 soybean lines links structural variation to maturity | Oilseed Genomics Lab, Cahokia University | bioRxiv 2026.05.19.728455 | CC BY | We assembled 120 soybean lines from long reads and built a graph holding 310,000 structural variants. Variants missing from the single reference explain part of the heritability of maturity and seed protein. The graph and a genome browser are available to the community. |
| MA-2606-08 | 2026-05-21 | PubMed alert | deep learning genomics | Diffusion-based design of small protein binders with experimental screening | Protein Design Institute, Esker Bay | Protein Engineering Methods 5(3):88 | Academic licence | We generated binders of 60 to 90 amino acids against eight targets and tested 96 designs for each. Six targets gave at least one binder with nanomolar affinity. Structure prediction confidence was the best single filter before synthesis. |
| MA-2606-09 | 2026-05-21 | bioRxiv alert | bioinformatics new software | Contig binning across thousands of metagenomes with contrastive learning | Microbial Systems Lab, Esker Bay | bioRxiv 2026.05.20.728791 | MIT | Multi-sample binning recovers more genomes but scales badly. Our contrastive model bins 4,000 gut and soil metagenomes in two days on one GPU and recovers 18% more near-complete genomes than the best current tool. |
| MA-2606-10 | 2026-05-22 | GitHub release | releases: watched repositories | SkimCaller v1.3.0 | SkimCaller developers | skimcaller/skimcaller v1.3.0 | Apache-2.0 (code); CC BY-NC 4.0 (trained weights) | Licence change: SkimCaller source code moves from an academic-only licence to Apache-2.0. The trained network weights stay under CC BY-NC 4.0. Also in this release: faster pileup, CSI index support, new training tutorial. |
| MA-2606-11 | 2026-05-22 | PubMed alert | bioinformatics new software | Cell-type deconvolution of spatial transcriptomics with matched histology | Computational Pathology Group, Lakemont Medical School | Spatial Biology Reports 3(5):51 | MIT | We combine tissue images with spot-level expression to estimate cell-type mixtures in spatial transcriptomics data. Adding histology improved agreement with imaging-based counts in breast and kidney sections. |
| MA-2606-12 | 2026-05-23 | bioRxiv alert | deep learning genomics | Faster structure prediction for large protein assemblies on consumer hardware | Protein Design Institute, Esker Bay | bioRxiv 2026.05.22.729210 | Non-commercial | Memory limits the size of complexes that can be predicted on one GPU. We split attention across overlapping chain groups and predict assemblies of up to 6,000 residues on a 24 GB card with little loss of accuracy. |
| MA-2606-13 | 2026-05-25 | PubMed alert | bioinformatics new software | Reference choice changes diversity estimates in full-length 16S surveys | Microbial Systems Lab, Esker Bay | Microbiome Informatics 11(5):402-415 | CC BY | We classified full-length 16S reads from 600 samples against four reference databases. Genus-level richness varied by up to 22% with the database alone. We offer a short checklist for reporting database versions. |
| MA-2606-14 | 2026-05-26 | Newsletter | low-pass sequencing imputation | HarvestCloud Impute: upload low-pass reads, get genotypes back overnight | HarvestCloud Genomics (vendor) | HarvestCloud product newsletter, May 2026 | Subscription service | Send us FASTQ files at 0.4x or higher and receive imputed genotypes the next morning. Our reference panels cover maize, soybean, cotton, cattle and swine, with typical concordance above 98%. Processing runs in our own cloud. Introductory pricing through August. |
| MA-2606-15 | 2026-05-26 | PubMed alert | long-read sequencing methods | Long-read sequencing resolves structural variants in undiagnosed rare disease | Clinical Genomics Network of the Upper Plains | Clinical Sequencing Practice 6(5):129 | CC BY | Among 340 families with no diagnosis after short-read exome or genome sequencing, long reads gave a diagnosis in 11%. Most new findings were repeat expansions and complex rearrangements. Average turnaround was 19 days. |
| MA-2606-16 | 2026-05-27 | GitHub release | releases: watched repositories | SwapCheck: repository will be archived at the end of 2026 | SwapCheck maintainers | swapcheck/swapcheck, notice of 27 May 2026 | MIT | The grant that paid for SwapCheck has ended. We will answer issues and fix serious bugs until 31 December 2026, after which the repository becomes read-only. Version 1.9 is the last planned release. Existing installs will keep working. We suggest new users look at TwinTag, which reads the same … |
| MA-2606-17 | 2026-05-27 | bioRxiv alert | genomic prediction plants | Multi-trait genomic prediction of yield and grain quality in rice using factor-analytic kernels | Rice Breeding Informatics Group, Bayou Teche University | bioRxiv 2026.05.26.729604 | GPL-3 | Grain quality is costly to measure. We use a factor-analytic kernel to borrow information from yield trials for five quality traits in 1,900 rice lines. Predictive ability for quality traits rose by 0.04 to 0.09 when at least half the lines had yield records. |
| MA-2606-18 | 2026-05-28 | bioRxiv alert | deep learning genomics | SiteFormer: a transformer for genotype-by-environment prediction across crops and trees | Center for Predictive Agronomy, Marengo University | bioRxiv 2026.05.28.729951 | MIT (code) | Predicting performance at new sites is a central problem in breeding. SiteFormer reads marker genotypes and daily weather series together and learns their interaction. Trained on 58,000 maize hybrid records it outperforms a GBLUP model with environmental covariates by 13% in predictive ability at … |
| MA-2606-19 | 2026-05-28 | PubMed alert | bioinformatics new software | Polygenic score transfer across ancestries with local effect sharing | Statistical Genetics Unit, Lakemont Medical School | Human Prediction Genetics 2(5):17 | MIT | Polygenic scores lose accuracy outside the population they were trained in. We share effect estimates locally along the genome and improve prediction of lipid traits in three under-represented groups by 9% to 21%. |
| MA-2606-20 | 2026-05-29 | bioRxiv alert | genomic prediction plants | Drone canopy time series improve genomic prediction of maize yield | Center for Predictive Agronomy, Marengo University | bioRxiv 2026.05.28.730018 | MIT | We combined weekly drone images with marker data from 2,200 maize plots. Canopy growth curves up to flowering raised predictive ability for yield from 0.48 to 0.57. Most of the gain came from three flights. |
| MA-2606-21 | 2026-05-30 | GitHub release | releases: watched repositories | brickzip v1.0.0-rc2 | brickzip developers | brickzip/brickzip v1.0.0-rc2 | BSD-3 | Second release candidate. Block header layout changed since rc1, so files written by rc1 must be rewritten. We expect the file format to be frozen at 1.0.0 final; please do not archive data with a release candidate. |
| MA-2606-22 | 2026-05-31 | PubMed alert | conifer OR Pinus genomics | Near-infrared spectra and markers together predict wood density in radiata pine | Wood Quality Group, Tasman Forest Research Centre | Journal of Forest Genomics 14(5):e109 | CC BY | Increment cores from 1,310 radiata pine trees were scanned by near-infrared spectroscopy and genotyped with 36,000 markers. A combined model predicted wood density slightly better than markers alone (0.58 against 0.54). Scanning costs were about one tenth of genotyping costs. Spectra from green … |
| MA-2606-23 | 2026-06-01 | GitHub release | releases: watched repositories | Hapstack v0.9.2 | Hapstack developers | hapstack/hapstack v0.9.2 | MIT | Now reads CSI-indexed BAM and CRAM. Earlier versions looked only for a .bai file and stopped with 'index not found' on chromosomes longer than 512 Mb. No change to phasing results. |
| MA-2606-24 | 2026-06-01 | PubMed alert | conifer OR Pinus genomics | Chromosome-scale assembly of the fusiform rust fungus from a single-aeciospore culture | Forest Pathology Laboratory, Ochlockonee University | Fungal Genome Resources 4(6):e33 | CC0 (data) | We present a chromosome-scale assembly of Cronartium quercuum f. sp. fusiforme, the cause of fusiform rust on southern pines. The assembly spans 18 chromosomes and 93 Mb per haplotype, with 13,400 predicted genes, 640 of them candidate effectors. Reads and annotation are in the public domain. |
| MA-2606-25 | 2026-06-02 | PubMed alert | conifer OR Pinus genomics | CrossCaster: genomic prediction of untested crosses with additive and dominance effects in loblolly pine and hybrid eucalyptus | Forest Quantitative Genetics Lab, Altamaha State University | Journal of Forest Genomics 14(6):e118 | GPL-3 (code) | Breeding values predict what a parent passes on but not how a particular pair of parents will combine. CrossCaster is an R package that fits additive and dominance marker effects together and ranks untested crosses by expected family mean. Across 62 loblolly pine and 48 hybrid eucalyptus full-sib … |
| MA-2606-26 | 2026-06-02 | bioRxiv alert | conifer OR Pinus genomics | Genome-wide association of bud flush timing in Norway spruce | Boreal Tree Genomics Group, Norrland | bioRxiv 2026.06.01.731177 | CC BY | We tested exome-capture variants from 4,600 Norway spruce trees for association with bud flush in three common gardens. Eleven loci passed the threshold and together explained 6% of the variance. One lies near a FLOWERING LOCUS T-like gene reported earlier. |
| MA-2606-27 | 2026-06-02 | GitHub release | bioinformatics new software | flowlint v0.4.0 | flowlint developers | flowlint/flowlint v0.4.0 | MIT | Style and error checker for Nextflow pipelines. This release adds checks for unpinned container versions and for processes with no memory request. Can run as a pre-commit hook. |
| MA-2606-28 | 2026-06-03 | GitHub release | releases: watched repositories | LoPhase v2.4.0 | LoPhase developers | lophase/lophase v2.4.0 | MIT | Fixes a genetic-map lookup error on very long chromosomes (issue 412). Positions above 1,073,741,823 bp were given the wrong recombination rate when --map was used. Versions 2.1.0 to 2.3.2 are affected. Also: default number of ancestral haplotypes raised from 30 to 40, default output is now BCF … |
| MA-2606-29 | 2026-06-03 | Newsletter | long-read sequencing methods | Webinar series: getting more from long-read data | Kestrel Sequencing Systems (vendor) | Kestrel customer newsletter, June 2026 | Free registration | Four Tuesday webinars in July cover library preparation, base modification calling, human structural variant analysis and instrument care. Recordings will be available to registered customers. |
| MA-2606-30 | 2026-06-03 | bioRxiv alert | bioinformatics new software | How well do large language models write bioinformatics pipelines? A benchmark of 240 tasks | Research Software Group, Palouse Plains University | bioRxiv 2026.06.02.731460 | MIT (benchmark) | We tested nine language models on 240 tasks taken from real pipeline requests. The best model produced a working script for 71% of tasks, but 14% of the scripts that ran gave wrong results with no error message, mostly from coordinate system and strand mistakes. Giving models a small test file cut … |
| MA-2606-31 | 2026-06-04 | Mailing list | releases: watched repositories | \[lophase-announce\] LoPhase 2.4.0 is out, please upgrade if you work with large genomes | LoPhase developers | lophase-announce, 4 June 2026 | MIT | We have released LoPhase 2.4.0. If your chromosomes are longer than about 1.07 Gb and you use a genetic map, imputed genotypes toward the far end of each chromosome will be less accurate than they should be in every version from 2.1.0 on. We recommend upgrading and re-running. Thanks to the lily … |
| MA-2606-32 | 2026-06-04 | PubMed alert | bioinformatics new software | Guide RNA selection for multi-copy genes in hybrid poplar | Tree Biotechnology Lab, Altamaha State University | Plant Editing Protocols 7(6):58 | GPL-3 | Allelic differences in hybrid poplar often defeat guide RNAs designed from one reference. We supply a tool that picks guides matching both subgenomes and report editing at 37 of 40 targets. |
| MA-2606-33 | 2026-06-05 | bioRxiv alert | deep learning genomics | SylvaLM: a genomic language model for woody plants (version 2) | Institute for Computational Botany, Tualatin | bioRxiv 2026.05.20.728840v2 | Apache-2.0 (code and weights) | Genomic language models trained on animals or annual plants transfer poorly to trees. We trained SylvaLM on 41 plant genomes, including three conifers, at two sizes (650 million and 7 billion parameters). SylvaLM improves gene boundary prediction in poplar and oak and separates functional from … |
| MA-2606-34 | 2026-06-05 | bioRxiv alert | long-read sequencing methods | Base modification calling from nanopore reads in human brain tissue | Epigenome Technology Center, Lakemont Medical School | bioRxiv 2026.06.04.731802 | Non-commercial | We trained a caller that separates 5-hydroxymethylcytosine from 5-methylcytosine in neurons. Agreement with chemical methods was 0.94 at 20x coverage. Performance in other tissues is not yet known. |
| MA-2606-35 | 2026-06-05 | PubMed alert | bioinformatics new software | Real-time phylodynamics for respiratory virus surveillance | Public Health Computing Group, Upper Plains | Outbreak Informatics 5(6):211 | GPL-3 | We describe a streaming method that updates effective reproduction number estimates as viral genomes arrive. In a retrospective test on two winter seasons, growth was flagged six days earlier than by weekly batch analysis. |
| MA-2606-36 | 2026-06-06 | bioRxiv alert | deep learning genomics | Predicting antigen specificity from paired T cell receptor sequences | Immune Repertoire Lab, Lakemont Medical School | bioRxiv 2026.06.05.731954 | Academic licence | We trained a paired-chain model on 190,000 receptor sequences with known targets. Performance on unseen antigens was modest (AUROC 0.63), in line with other recent methods, and depended strongly on similarity to the training peptides. |
| MA-2606-37 | 2026-06-08 | GitHub release | releases: watched repositories | PedWeave v3.2.0 | PedWeave developers | pedweave/pedweave v3.2.0 | GPL-3 | Block-sparse likelihoods remove the old 20,000-individual limit. Tested to 60,000 individuals with 50K markers on one 64-core node. Parent assignment now works with either or both parents missing from the marker data. New --known-parents option for checking against control crosses. See full notes … |
| MA-2606-38 | 2026-06-08 | PubMed alert | genomic prediction plants | Factor-analytic kernels for multi-trait genomic prediction of yield and grain quality in rice | Rice Breeding Informatics Group, Bayou Teche University | Crop Prediction Science 3(2):64-79 | GPL-3 | Grain quality is costly to measure. We use a factor-analytic kernel to borrow information from yield trials for five quality traits in 1,900 rice lines. Predictive ability for quality traits rose by 0.03 to 0.08 when at least half the lines had yield records. R code is provided. |
| MA-2606-39 | 2026-06-08 | PubMed alert | deep learning genomics | Deep learning spectral libraries for data-independent acquisition proteomics | Proteomics Methods Group, Esker Bay | Mass Spectrometry Informatics 18(6):900-914 | Apache-2.0 | Predicted spectral libraries now rival libraries built from experiments. Our retention-time model lowers missing values across 300 plasma samples and finds 9% more proteins at a 1% false discovery rate. |
| MA-2606-40 | 2026-06-09 | Mailing list | releases: watched repositories | \[pedweave-users\] v3.2.0 released: bigger pedigrees on one node | PedWeave developers | pedweave-users, 9 June 2026 | GPL-3 | PedWeave 3.2.0 is now on GitHub and bioconda. The main change is scale: the 20,000-individual ceiling is gone. Please report any odd sibships in open-pollinated material, where we have less test data than we would like. |
| MA-2606-41 | 2026-06-09 | PubMed alert | conifer OR Pinus genomics | Low-pass sequencing matches a 50K SNP array for genomic selection in slash pine | Southern Pine Breeding Program, Ochlockonee University | Journal of Forest Genomics 14(6):e121 | CC BY (paper) | SNP arrays are the standard for genomic selection in southern pines but are fixed in content. We sequenced 1,050 slash pine trees at 1x, down-sampled to 0.5x and 0.25x, imputed without a reference panel, and compared breeding value prediction with a 50K array on the same trees. Predictive ability … |
| MA-2606-42 | 2026-06-09 | bioRxiv alert | bioinformatics new software | Short eDNA markers for tracking invasive carp in the lower Mississippi basin | Aquatic Ecology Unit, Bayou Teche University | bioRxiv 2026.06.08.732209 | CC BY | We designed and field-tested three short mitochondrial markers for invasive carp. Detection in turbid water was best with 5-micron filters. A simple occupancy model corrects for missed detections. |
| MA-2606-43 | 2026-06-10 | PubMed alert | plant pangenome | RootGraph builds pangenome graphs for very large plant genomes one chromosome at a time | Cereal Genomics Unit, Palouse Plains University | Plant Genome Methods 8(2):211-226 | BSD-3 | Pangenome graphs are hard to build for genomes above 10 Gb because memory grows with total sequence. RootGraph adds a per-chromosome mode that builds and joins chromosome graphs. We built a graph from ten bread wheat assemblies (about 16 Gb each) in nine days with a peak of 1.3 TB of memory, … |
| MA-2606-44 | 2026-06-10 | Newsletter | conifer OR Pinus genomics | Gulf States Forest Genomics Workshop: dates announced | Workshop organizing committee | Workshop announcement, 10 June 2026 | n/a | The 2026 workshop will be held 14 to 16 October in Hattiesburg, Mississippi. Registration opens 1 July and poster abstracts are due 14 August. Sessions include low-pass genotyping, rust resistance, and genomic selection in operational breeding programs. |
| MA-2606-45 | 2026-06-11 | GitHub release | releases: watched repositories | SwiftREML v0.7.1 | SwiftREML developers | swiftreml/swiftreml v0.7.1 | MIT | Maintenance release. Fixes a build error with recent compilers and a typing mistake in the help text. Multi-trait models are still planned for 0.8. |
| MA-2606-46 | 2026-06-11 | bioRxiv alert | deep learning genomics | Federated training of genomic models across hospital biobanks | Statistical Genetics Unit, Lakemont Medical School | bioRxiv 2026.06.10.732518 | MIT | Privacy rules keep hospital genomes apart. We trained variant effect models across five biobanks without moving individual data and matched 96% of the accuracy of pooled training. Communication cost, not computing, was the bottleneck. |
| MA-2606-47 | 2026-06-12 | PubMed alert | conifer OR Pinus genomics | A low-cost SNP panel for seed orchard identity checks in longleaf pine | Southern Pine Breeding Program, Ochlockonee University | Tree Seed Science 31(2):73-81 | CC BY | We selected 96 SNPs that separate 410 longleaf pine orchard clones with a match probability below one in a billion. The panel found 5% mislabeled ramets in two working orchards. Primer sequences and the genotypes of 12 widely shared clones are supplied. |

## methods\_watchlist.xlsx

[Open the file](inputs/methods_watchlist.xlsx) · Excel workbook, 17 KB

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
| MW-008 | VoltAlign | Read alignment on a GPU | Alignment | BSD-3 | 2025-04-21 | Watch | Index support for genomes over 4 Gb | Joshua | 2025-11-06 | 2026-05-18 | Very fast on human data. Index is 32-bit, so our genome will not load. |
| MW-009 | TaxaSieve | Screens reads for fungal and bacterial contamination | Read QC | MIT | 2025-04-21 | Watch | A database that includes pine endophytes | Joe | 2025-05-29 | 2026-05-18 | Quiet project. Last commit 29 May 2025. |
| MW-010 | ScafTide | Scaffolding of very large assemblies | Assembly | GPL-3 | 2025-05-19 | Watch | A release that takes HiFi and Hi-C together | Joshua | 2025-07-14 | 2026-05-18 | Wanted for the slash pine assembly if it arrives unscaffolded. |
| MW-011 | SylvaLM | Language model for plant genomes; scores variants and genes | Annotation, variant ranking | Apache-2.0 | 2025-06-16 | Watch | (1) Conifers in the training set and (2) a size that runs on one of our 24 GB cards | Joshua | 2026-01-14 | 2026-05-18 | First heard of in a conference talk in June 2025. Project page in January 2026 promised a paper this spring. |
| MW-012 | Haplotype-based GWAS kit | Tests haplotypes in place of single SNPs | Association | GPL-3 | 2025-06-16 | Closed | - | Lauren | 2025-12-02 | 2026-01-20 | Linkage in our population is too short for it to help. |
| MW-013 | Low-pass sequencing in place of the 50K array | Method, not a tool | Genotyping | n/a | 2025-07-21 | Test | Our own pilot: comparison with the array, report due September 2026. Also looking for a published side-by-side in a southern pine. | Cheyenne | 2026-03-30 | 2026-05-18 | Pilot batches LP01 to LP03 done. LP04 goes on the sequencer the week of 6 July. |
| MW-014 | RootGraph | Pangenome graphs for large genomes | Structural variants | BSD-3 | 2025-08-18 | Watch | A published build on a plant genome over 10 Gb that stays under 2 TB of memory | Joshua | 2026-02-09 | 2026-05-18 | Earlier builds were rice and tomato. We have one pine assembly today. Slash pine assembly is due from the vendor in November 2026. |
| MW-015 | SeedChip viewer | Browser for array marker positions | Array genotyping | MIT | 2025-09-22 | Closed | - | Cheyenne | 2026-04-02 | 2026-05-18 | Adopted. Running on the lab server since April. |
| MW-016 | brickzip | Lossless FASTQ compression, about 5 times smaller than raw and 40% smaller than gzip | Storage | BSD-3 | 2025-10-20 | Watch | Version 1.0 final with a frozen file format | Alan | 2026-04-24 | 2026-05-18 | rc1 came out 24 April 2026. |
| MW-017 | SkimCaller | Neural network genotype calls from low-pass reads | Genotyping | Academic only | 2025-11-17 | Watch | A licence that lets a company use it | Cheyenne | 2025-12-11 | 2026-05-18 | Good published results on spruce at 0.5x. Licence is the only thing stopping a test. |
| MW-018 | Off-the-shelf pipeline for low-pass | Community Nextflow pipeline | Workflow | MIT | 2025-12-15 | Closed | - | Joshua | 2026-02-18 | 2026-03-16 | Assumes a human reference panel throughout. |
| MW-019 | Hapstack | Phasing from haploid megagametophyte reads | Phasing | MIT | 2026-02-16 | Test | Test on 48 megagametophyte libraries from tree 7-1042; Cheyenne reports at the July meeting | Cheyenne | 2026-05-06 | 2026-05-18 | Moved to Test in the May issue. |
| MW-020 | PedWeave | Rebuilds pedigrees and finds missing pollen parents | Parentage | GPL-3 | 2026-02-16 | Watch | Runs all 31,400 genotyped trees at once on one 512 GB node | Joshua | 2026-04-29 | 2026-05-18 | 3.1 stopped at 20,000 individuals. |
| MW-021 | Trial map dashboards | Maps of trial sites with marker summaries | Reporting | MIT | 2026-03-16 | Closed | - | Paul | 2026-03-10 | 2026-04-20 | Paul's team built their own. |
| MW-022 | IsoLoom | Full-length isoforms from long reads | RNA-seq | GPL-3 | 2026-03-16 | Watch | Any use on a genome with introns over 100 kb | Joshua | 2026-03-12 | 2026-05-18 | Pine introns are long. Authors have only tried it on maize. |
| MW-023 | RustFx | Predicts effector genes in rust fungi | Rust resistance | MIT | 2026-05-18 | Watch | A check against effectors proven in the lab | Marilyn | 2026-05-12 | 2026-05-18 | New in May. |
| MW-024 | SwiftREML | Sparse solver for single-step GBLUP | Breeding values | MIT | 2026-05-18 | Watch | Multi-trait models | Lauren | 2026-05-04 | 2026-05-18 | New in May. Lauren needs height, volume and rust in one model before it is any use. |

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
| 2026-05-21 | Carl | Everyone is talking about AI. Has anyone shown it beats what we do now for predicting tree performance? |   |
| 2026-05-21 | Paul | Breeding values tell me which parents are good. Is there anything that tells me which two to cross? |   |
| 2026-05-21 | Marilyn | A sales rep at the co-op meeting said we could upload low-pass reads to HarvestCloud and get genotypes back the next day. Could we use that for slash pine? |   |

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

## saved\_pages\_2026-06.pdf

[Open the file](inputs/saved_pages_2026-06.pdf) · PDF, 49 KB

```
--- page 1 of 10 ---
1
GitHub release page, lophase/lophase   |   saved 4 June 2026
LoPhase v2.4.0
Released 3 June 2026. MIT licence. Binaries, container image and source attached.
Please read if your chromosomes are longer than 1.07 Gb
Issue 412. When a genetic map is supplied with --map, LoPhase looks up the recombination rate between
neighboring sites. The lookup table used a position index that overflowed at 1,073,741,823 bp (2^30 - 1).
Every site beyond that point was given the rate of the last map interval before it. Imputation still ran to the end
and gave no warning.
Affected: versions 2.1.0 to 2.3.2 with --map. Runs without --map are not affected. Sites before 1,073,741,823
bp are not affected.
How much it matters: we imputed 220 spruce trees at 0.6x, with a map, and compared the result with 20x
data from the same trees.
Squared correlation between imputed and true dosage
Part of chromosome
v2.3.2
v2.4.0
Before 1.07 Gb
0.88
0.88
After 1.07 Gb
0.79
0.88
What to do: upgrade and impute again from the same BAM or CRAM files. There is no way to correct
existing output files.
Changes to defaults
• Number of ancestral haplotypes (--k) is now 40. It was 30. Results from different values of --k should not
be pooled. Use --k 30 to keep the old behavior.
• Output is now BCF with a CSI index. Use --out-vcf to get bgzipped VCF as before.
Other
• Peak memory about 22% lower at 400 samples.
• Run time unchanged.
• --threads 0 now means all available cores.
• Documentation for outbred species without a reference panel has been rewritten.

--- page 2 of 10 ---
2
GitHub notice, swapcheck/swapcheck   |   saved 28 May 2026
SwapCheck will be archived at the end of 2026
Pinned notice, 27 May 2026. MIT licence. Latest version 1.9 (March 2026).
SwapCheck was written to catch swapped and mislabeled samples in breeding and seed laboratories. The
grant that paid for it ended this spring and both maintainers have moved to other work.
What happens when
• Until 31 December 2026: we answer issues and fix serious bugs.
• After 31 December 2026: the repository is read-only. No fixes of any kind.
• Existing installs and containers keep working. Nothing expires or phones home.
What we suggest
We have looked at TwinTag (version 1.2, MIT licence, four active maintainers at two institutes) and think it is
the natural next home for our users. It reads SwapCheck marker panel files without changes and takes VCF
or BCF. Its match score is on a different scale, so cut-offs need to be set again on samples whose identity
you know.
SwapCheck 1.9 and TwinTag 1.2 on 960 barley samples with 24 planted swaps
Swaps found
False alarms
Time
SwapCheck 1.9
24 of 24
1
4 min
TwinTag 1.2
24 of 24
0
3 min
Thank you to everyone who sent bug reports over the last six years.

--- page 3 of 10 ---
3
Journal of Forest Genomics 14(6):e118, article page   |   saved 3 June 2026
CrossCaster: genomic prediction of untested crosses with
additive and dominance effects in loblolly pine and hybrid
eucalyptus
Published 2 June 2026. Forest Quantitative Genetics Lab, Altamaha State University. Earlier versions on bioRxiv
(2026.02.11.704418).
From the Results
We removed one full-sib family at a time, trained on the rest, and predicted the mean of the missing family.
Predictive ability is the correlation between predicted and observed family means.
Table 2. Predictive ability for untested families
Species and trait
Families (trees)
Additive only
Additive + dominance
Loblolly pine, volume at age 6
62 (3,100)
0.41
0.52
Loblolly pine, stem straightness
62 (3,100)
0.38
0.39
Loblolly pine, rust resistance
62 (3,100)
0.47
0.48
Hybrid eucalyptus, volume at age 4
48 (2,640)
0.44
0.63
Hybrid eucalyptus, pulp yield
48 (2,640)
0.50
0.52
Standard errors 0.03 to 0.05.
The gain for volume in loblolly pine fell as the number of training families was reduced. With 40 families it
was 0.05, and with 20 families it could not be told from zero.
From the Methods
Trees were genotyped with 50K arrays. CrossCaster needs marker data for both parents of a candidate cross,
and marker data and trait records for trees from tested full-sib families. Fitting 3,100 trees and 46,000 markers
took 2.5 hours and 140 GB of memory on 64 cores. Output is a ranked table of all possible crosses among a
list of parents, with a standard error for each.
From the Discussion
Dominance is of use only where the same cross will be repeated, through control pollination or cloning.
Programs that deploy open-pollinated seed should expect little benefit. Parents unrelated to the training
families were predicted poorly.
Availability
CrossCaster 1.0, R package, GPL-3.

--- page 4 of 10 ---
4
GitHub release page, pedweave/pedweave   |   saved 9 June 2026
PedWeave v3.2.0
Released 8 June 2026. GPL-3 licence. Also on bioconda.
PedWeave rebuilds parentage and sibling groups from SNP data. This release replaces the dense likelihood
matrix with a block-sparse one. The limit of 20,000 individuals in 3.1 is gone.
Run time and peak memory, 50K markers, one node with 64 cores
Individuals
Run time
Peak memory
10,000
1.1 hours
38 GB
30,000
6.4 hours
128 GB
60,000
21 hours
410 GB
Parent assignment on simulated and real data
Data
Correct
Wrong
Left open
Simulated, both parents genotyped
98.6%
0.2%
1.2%
Simulated, mother only genotyped
93.4%
0.9%
5.7%
White spruce control crosses, 1,150 trees, both parents
genotyped
97.1%
0.6%
2.3%
New
• Pollen parents missing from the marker data are given a placeholder ID, so half-sib groups they fathered
are kept together.
• --known-parents compares the result with a table of control crosses and lists the disagreements.
• Reads PLINK files and VCF.
Known limits
• Open-pollinated families from orchards with many related clones are harder. We have tested only two
such sets, both under 3,000 trees, and would like to hear from users who have more.
• Input format for known parents has changed since 3.1. See the manual.

--- page 5 of 10 ---
5
bioRxiv 2026.05.28.729951, full text   |   saved 29 May 2026
SiteFormer: a transformer for genotype-by-environment
prediction across crops and trees
Posted 28 May 2026. Not peer reviewed. Center for Predictive Agronomy, Marengo University. Code and maize weights MIT.
From the Results
Table 1. Predictive ability at sites left out of training
Species and trait
Records
Sites
GBLUP with weather
covariates
SiteFormer
Maize hybrids, grain yield
58,000
112
0.55
0.62
Winter wheat, grain yield
12,000
41
0.51
0.53
Loblolly pine, height at age 5
2,900
14
0.36
0.34
Standard error 0.01 for maize, 0.02 for wheat, 0.04 for pine.
To see how much data the model needs, we trained on random parts of the maize set. SiteFormer passed
GBLUP at about 15,000 records and kept improving after that. Below 10,000 records GBLUP was as good or
better.
Starting from the maize weights and continuing on the pine data did not help (0.33).
From the Methods
The maize model was trained for 31 hours on four GPUs with 80 GB each. The pine model was trained for 5
hours on one of the same GPUs. GBLUP ran in 20 minutes on 32 CPU cores. Pine data came from a public set
of 2,900 clonal records at 14 sites across the southeastern United States, with daily weather for the first five
growing seasons.
From the Discussion
Long-lived species offer fewer records and one planting per site. We expect large pooled data sets across
breeding programs to be needed before models of this kind pay off in trees.

--- page 6 of 10 ---
6
bioRxiv 2026.05.20.728840v2, full text and model page   |   saved 8 June 2026
SylvaLM: a genomic language model for woody plants (version
2)
Version 2 posted 5 June 2026. Not peer reviewed. Institute for Computational Botany, Tualatin. Code and weights Apache-2.0.
From the Results
The training set holds 41 plant genomes. Three are conifers: Norway spruce, Douglas-fir and loblolly pine.
Repeats make up most conifer sequence, so conifer genomes were sampled at one tenth of their length.
Table 3. Telling functional variants from neutral ones without further training (AUROC; 0.5 is chance, 1.0 is
perfect)
Test set
Conservation score
SylvaLM 650M
SylvaLM 7B
Arabidopsis, 2,100 variants
0.79
0.84
0.88
Poplar, 640 variants
0.75
0.79
0.82
Conifers, 310 variants (new in version 2)
0.73
0.70
0.74
95% intervals for conifers are about 0.06 either way.
The conservation score is computed from a multiple alignment of 60 plant genomes and needs no GPU.
Table 5. GPU memory needed to score variants
Model
Memory
Variants per hour
650M
14 GB
40,000
7B
62 GB
6,500
From the Discussion
Performance in conifers trails that in flowering plants. More conifer genomes, and better ways of sampling
them, are the obvious next steps. A version trained on nine conifers is in preparation.

--- page 7 of 10 ---
7
Plant Genome Methods 8(2):211-226, article page   |   saved 11 June 2026
RootGraph builds pangenome graphs for very large plant
genomes one chromosome at a time
Published 10 June 2026. Cereal Genomics Unit, Palouse Plains University. Software BSD-3.
From the Results
Table 1. Graph building for ten bread wheat assemblies of about 16 Gb each
Mode
Peak memory
Time
Graph size on disk
Whole genome
3.2 TB
13 days
410 GB
One chromosome at a time
1.3 TB
9 days
418 GB
96 cores. The 1.3 TB peak came from chromosome 3B, the longest, at about 0.85 Gb in each assembly.
Memory in per-chromosome mode grows with the summed length of one chromosome across all assemblies.
Two assemblies are the minimum, and most of the gain in structural variant recovery was reached with five.
Table 2. Structural variants recovered from short reads, 12 lines with long-read truth sets
Reference used
Recovered
False
Single reference
61%
9%
Graph of 2 assemblies
63%
9%
Graph of 5 assemblies
67%
8%
Graph of 10 assemblies
68%
8%
From the Discussion
Conifer genomes are larger again, with chromosomes of up to 2 Gb. We have not tried one. From the figures
above we expect a graph of two or three conifer assemblies to fit on a 2 TB machine.

--- page 8 of 10 ---
8
GitHub release page, skimcaller/skimcaller   |   saved 26 May 2026
SkimCaller v1.3.0
Released 22 May 2026.
Licence
From this version the source code is under Apache-2.0. Earlier versions were for academic use only.
The trained weights (spruce-v1, barley-v2) stay under CC BY-NC 4.0. They were trained on data given to us
on non-commercial terms and we cannot change that. Companies may use the code with weights they train
themselves. We are collecting data for a set of weights with open terms and hope to have it by the end of
2026, but cannot promise a date.
Training your own weights
The new tutorial takes you through training on your own species. You need low-pass reads and a truth set
from the same trees at 20x or more. We recommend at least 200 trees in the truth set. With fewer than 100,
results were no better than standard genotype likelihoods.
Other changes
• Pileup step is three times faster.
• CSI indexes are supported.
• Runs on one GPU with 12 GB or more. CPU mode is about 15 times slower.

--- page 9 of 10 ---
9
Journal of Forest Genomics 14(6):e121, article page   |   saved 10 June 2026
Low-pass sequencing matches a 50K SNP array for genomic
selection in slash pine
Published 9 June 2026. Southern Pine Breeding Program, Ochlockonee University. Earlier version on bioRxiv
(2026.05.18.728102).
From the Results
Table 2. Array and low-pass sequencing on the same 1,050 trees
Method
Imputed dosage r²
Predictive ability,
volume
Predictive ability,
rust
Cost per tree
50K array
-
0.39
0.44
$34
Low-pass, 1x
0.90
0.39
0.45
$41
Low-pass, 0.5x
0.84
0.38
0.44
$25
Low-pass, 0.25x
0.71
0.33
0.38
$17
Predictive ability from ten-fold cross-validation, standard error 0.02. Cost covers library and sequencing, not staff or computing.
Figure 2. Predictive ability by depth. Thin lines show the 50K array.
From the Methods
Reads were aligned to a chromosome-scale slash pine assembly (12 chromosomes, 1.4 to 2.0 Gb). Genotypes
were imputed with LoPhase 2.3.1 using a consensus genetic map and 30 ancestral haplotypes, with all 1,050
trees in one run. Breeding values came from single-step GBLUP.
From the Discussion
Pooling all trees in one run helped. In a subset of 300 trees, dosage r² at 0.5x fell to 0.79.

--- page 10 of 10 ---
10
HarvestCloud Genomics, product page   |   saved 27 May 2026
HarvestCloud Impute
Vendor page. Introductory pricing until 31 August 2026.
Upload low-pass reads this afternoon and pick up imputed genotypes tomorrow morning. No servers, no
software, no waiting for IT.
How it works
• Upload FASTQ files at 0.4x coverage or higher through your browser or our command line tool.
• We align, impute against our reference panels and check quality in our own cloud, hosted in the United
States.
• Download VCF files or a marker table. Files are kept for 90 days unless you ask us to delete them.
Reference panels
Species
Sequenced lines or animals
Typical concordance
Maize
4,100
98.6%
Soybean
2,700
98.9%
Upland cotton
1,150
98.1%
Cattle
6,300
99.0%
Swine
3,900
98.7%
Questions
My species is not listed. We can build a panel for you. A custom panel needs at least 500 individuals at 15x
or more, and is quoted separately.
Who owns the data? You do. Customer data may be used in aggregate to improve our panels unless you
opt out in your contract.
What does it cost? $9 per sample for listed species, minimum 96 samples.
```
