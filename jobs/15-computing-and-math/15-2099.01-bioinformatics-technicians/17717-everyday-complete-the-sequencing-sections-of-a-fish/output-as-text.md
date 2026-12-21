# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Fig3.pdf

[Open the file](output/Fig3.pdf) · PDF, 49 KB

```
(a) 2024, before removal
Above dam
Below dam
U3
3
U2
2
U1
3
D1
3
D2
3
D3
3
(b) 2025, after removal
Above dam
Below dam
U3
3
U2
3
U1
3
D1
3
D2
3
D3
3
Site
Usable replicates
Catostomidae
Catostomus commersonii
White Sucker
Hypentelium nigricans
Northern Hog Sucker
Moxostoma sp.
Black/Golden Redhorse
Centrarchidae
Ambloplites rupestris
Rock Bass
Lepomis auritus
Redbreast Sunfish
Lepomis cyanellus
Green Sunfish
Lepomis macrochirus
Bluegill
Lepomis megalotis
Longear Sunfish
Micropterus dolomieu
Smallmouth Bass
Micropterus punctulatus
Spotted Bass
Pomoxis annularis
White Crappie
Cottidae
Cottus carolinae
Banded Sculpin
Cyprinidae
Cyprinus carpio
Common Carp
Dorosomatidae
Dorosoma cepedianum
Gizzard Shad
Fundulidae
Fundulus catenatus
Northern Studfish
Ictaluridae
Ameiurus natalis
Yellow Bullhead
Ictalurus punctatus
Channel Catfish
Leuciscidae
Campostoma sp.
Central/Largescale Stoneroller
Cyprinella galactura
Whitetail Shiner
Cyprinella spiloptera
Spotfin Shiner
Hybopsis amblops
Bigeye Chub
Luxilus chrysocephalus
Striped Shiner
Luxilus coccogenis
Warpaint Shiner
Nocomis micropogon
River Chub
Notropis micropteryx
Highland Shiner
Notropis photogenis
Silver Shiner
Pimephales notatus
Bluntnose Minnow
Rhinichthys obtusus
Western Blacknose Dace
Semotilus atromaculatus
Creek Chub
Percidae
Etheostoma blennioides
Greenside Darter
Etheostoma jessiae
Blueside Darter
Etheostoma rufilineatum
Redline Darter
Etheostoma simoterum
Snubnose Darter
Percina caprodes
Logperch
Percina evides
Gilt Darter
Salmonidae
Oncorhynchus mykiss
Rainbow Trout
Sciaenidae
Aplodinotus grunniens
Freshwater Drum
Positive replicates:
3, detected
2, detected
1, below the two-replicate rule
0, not found
```

## Fig3.tif

[Open the file](output/Fig3.tif) · picture, 1.8 MB

Picture, 4133 x 4888 pixels (1,871 KB).

## PruettFork\_manuscript\_v5.docx

[Open the file](output/PruettFork_manuscript_v5.docx) · Word document, 405 KB

Winona Gomez^(1,a), Vikram Gardner¹, Hassan Rodriguez¹, Jamal Freeman¹, Monique Ramos¹, Leticia Stone², Rachel Salazar¹

¹ Cherokee Bluff Aquatic Genetics, Knoxville, Tennessee, USA

² Upper Clinch Stream Trust, Tazewell, Tennessee, USA

^(a) Corresponding author: wgomez@cherokeebluffaquatic.com

Draft v5, 11 December 2026. For submission to the *Journal of Regional Freshwater Science*.

**Keywords:** 12S rRNA, barrier removal, Clinch River, eDNA, fish passage, MiFish

#### Abstract

(WG to write last.)

#### 1. Introduction

Thousands of small dams remain on streams of the eastern United States long after the mills they served have closed. Most are less than 5 m high, and few have any means of fish passage. They hold back sediment, replace riffles with slow water, and separate fish populations above and below (Poff and Hart 2002). Removal is now a common restoration measure, but the biological response is often not measured, or is measured once and too soon to interpret (Bellmore et al. 2019).

The Clinch River drainage of Tennessee and Virginia supports one of the richest temperate fish faunas in North America (Etnier and Starnes 1993). Many of its minnows, suckers and darters live in riffles and move only short distances in a season. For these species a dam 2 or 3 m high is a complete barrier, and it is not known how soon they return once the barrier is gone.

Environmental DNA (eDNA) metabarcoding identifies many species at once from a filtered water sample (Deiner et al. 2017). It needs no handling of fish and the same effort can be repeated exactly from year to year, which makes it well suited to before-and-after studies, provided that contamination and detection error are controlled (Goldberg et al. 2016). We used eDNA metabarcoding to compare the fish assemblage of Pruett Fork above and below Haskell Mill Dam one month before the dam was removed and again ten months after. We asked (1) which taxa were absent above the dam while it stood, (2) which of them were present above the dam site within a year of removal, and (3) how far upstream they had reached.

#### 2. Methods

##### 2.1 Study site

Pruett Fork is a third-order tributary of the Clinch River in Grainger County, Tennessee. It drains 96 km² of mostly forest and pasture and enters Norris Reservoir at river kilometre (rkm) 0. Haskell Mill Dam, a stone and concrete structure 2.9 m high built in about 1911, stood at rkm 8.2 and impounded about 0.6 km of stream. It was removed between 14 October and 8 November 2024 (Figures 1 and 2). We sampled three sites above the dam (U1 to U3, numbered moving upstream) and three below it (D1 to D3, numbered moving downstream; Table 1). Site U1 lay within the impoundment in 2024 and was free-flowing in 2025.

##### 2.2 Field sampling

We sampled all six sites at base flow on 10 and 11 September 2024 and on 9 and 10 September 2025. At each site we took three replicate 2-L water samples (A, B and C) spaced across the channel, working from D3 upstream. Samples were filtered on site through 0.8-µm cellulose nitrate membranes, and the filters were stored in Longmire’s buffer. Two field blanks of distilled water were filtered in each campaign with the same equipment.

##### 2.3 Laboratory methods

DNA was extracted with the DNeasy Blood & Tissue kit (Qiagen) in a room used only for eDNA. One extraction blank was included in each campaign. We amplified a fragment of the mitochondrial 12S rRNA gene of about 170 base pairs (bp) with the MiFish-U primers (Miya et al. 2015), using four PCR replicates per sample that were pooled before indexing. Each campaign also included one PCR negative control and one positive control, a mock community of eight tropical aquarium species. Libraries were sequenced on an Illumina MiSeq with v2 chemistry (2 × 150 bp), one run per campaign.

##### 2.4 Bioinformatic processing

We processed both runs with the same settings in our in-house workflow cbfish v2.3.1, run under Snakemake v8.25.3 (Mölder et al. 2021). The configuration file is File S1.

We trimmed primers from the 5′ end of each read with cutadapt v4.9 (Martin 2011), allowing an error rate of 0.1. Read pairs were discarded if either primer was missing or either trimmed read was shorter than 100 bp. We used DADA2 v1.34.0 (Callahan et al. 2016) in R v4.4.2 (R Core Team 2024) for quality filtering through chimera removal. Forward and reverse reads were truncated to 120 and 110 bp, and pairs were discarded if either read had an ambiguous base or more than two expected errors. Error rates were learned separately for each run, and amplicon sequence variants were inferred with pseudo-pooling. Pairs were merged if they overlapped by at least 20 bp without a mismatch. We then combined the runs, removed chimeras by the consensus method and kept variants of 155 to 190 bp.

The reference database, CBFish12S v4 (frozen 14 January 2026), held 1,186 12S rRNA sequences from 214 fish species known from the Tennessee and Cumberland drainages. Sequences came from GenBank and MitoFish (Zhu et al. 2023), both downloaded on 12 January 2026, plus 38 that we produced from vouchered specimens. Names followed Page et al. (2023). We searched the database with megablast in BLAST+ v2.16.0 (Camacho et al. 2009), with a maximum E-value of 10⁻²⁰ and up to 50 target sequences per query. Alignments had to cover at least 95% of the query. Variants were assigned to species at 98% identity or more and to genus at 95% to less than 98%. Where best hits tied between species, the variant was assigned to their lowest common ancestor. Unassigned variants and those assigned to human, cow, pig, chicken or dog were dropped.

For each variant, we subtracted the highest read count in any negative control from every field sample on the same run. Counts below 10 in a sample were then set to zero, and samples with fewer than 10,000 read pairs left were removed. One sample was excluded, replicate B from U2 in 2024. Counts for variants of the same taxon were summed. We considered a taxon detected at a site in a campaign when it was present in at least two field replicates, which at U2 in 2024 meant both of those remaining.

##### 2.5 Statistical analysis

Taxon richness was the number of taxa detected at a site in a campaign. We compared assemblages above and below the dam site with Jaccard dissimilarity on presence and absence data, calculated in the R package vegan v2.6-8 (Oksanen et al. 2024).

#### 3. Results

##### 3.1 Sequencing output

The two MiSeq runs produced 3,164,950 raw read pairs from the 36 field samples: 1,513,537 in 2024 and 1,651,413 in 2025, with a mean of 87,915.3 per sample (range 9,336 to 127,207). After all processing steps 74.3% of these read pairs remained (Table 2). One sample, replicate B from site U2 in 2024 (PF24-U2-B), was excluded because only 6,212 read pairs remained after filtering, below our minimum of 10,000; its filter had torn in the field. The final data set of 35 samples contained 75 amplicon sequence variants (ASVs) from 37 fish taxa in 11 families. Of these taxa, 35 were identified to species and two to genus only (*Campostoma* sp., which is Central Stoneroller *C. anomalum*, Largescale Stoneroller *C. oligolepis* or both, and *Moxostoma* sp., which is Black Redhorse *M. duquesnei*, Golden Redhorse *M. erythrurum* or both). The eight negative controls together contained 146 read pairs assigned to fish, with no more than 62 in any one control. All eight mock-community species were recovered in both positive controls.

##### 3.2 Fish detections

We detected 36 taxa at one or more sites, 35 before dam removal and 36 after (Figure 3, Table S2). The remaining taxon, Rainbow Trout (*Oncorhynchus mykiss*), was found in only one replicate in each year and did not meet our detection rule. Mean richness at the three sites above the dam rose from 13.7 taxa (range 9 to 19) in 2024 to 18.0 (range 11 to 24) in 2025. At the three sites below the dam it was 26.0 (range 24 to 27) in 2024 and 28.7 (range 25 to 32) in 2025.

Nine taxa that were detected only below the dam in 2024 were detected at one or more sites above it in 2025: Black/Golden Redhorse (*Moxostoma* sp.), Whitetail Shiner (*Cyprinella galactura*), Bigeye Chub (*Hybopsis amblops*), Warpaint Shiner (*Luxilus coccogenis*), River Chub (*Nocomis micropogon*), Highland Shiner (*Notropis micropteryx*), Greenside Darter (*Etheostoma blennioides*), Redline Darter (*E. rufilineatum*) and Logperch (*Percina caprodes*). All of them were detected at U1. Five had reached U2 (Whitetail Shiner, Warpaint Shiner, River Chub, Highland Shiner and Redline Darter) and one had reached U3 (River Chub), 6.1 km above the dam site. Three taxa that were detected above the dam in 2024 were not detected there in 2025: Spotted Bass (*Micropterus punctulatus*), White Crappie (*Pomoxis annularis*) and Common Carp (*Cyprinus carpio*).

##### 3.3 Assemblage similarity

(VG has this section. Text to follow separately.)

#### 4. Discussion

(WG to write once 3.1 and 3.2 are filled in.)

#### Acknowledgements

We thank the landowners along Pruett Fork for access and the volunteers of the Upper Clinch Stream Trust for help in the field. The Trust funded the field sampling.

#### Data availability

Raw sequence reads are in the NCBI Sequence Read Archive under BioProject PRJNA1398842. The workflow configuration is provided as File S1, primer and index sequences as Table S1, and all detections as Table S2.

#### References

Bellmore, J. R., G. R. Pess, J. J. Duda, and others. 2019. Conceptualizing ecological responses to dam removal: If you remove it, what’s to come? BioScience 69:26–39. https://doi.org/10.1093/biosci/biy152

Callahan, B. J., P. J. McMurdie, M. J. Rosen, A. W. Han, A. J. A. Johnson, and S. P. Holmes. 2016. DADA2: High-resolution sample inference from Illumina amplicon data. Nature Methods 13:581–583. https://doi.org/10.1038/nmeth.3869

Camacho, C., G. Coulouris, V. Avagyan, and others. 2009. BLAST+: architecture and applications. BMC Bioinformatics 10:421. https://doi.org/10.1186/1471-2105-10-421

Deiner, K., H. M. Bik, E. Mächler, and others. 2017. Environmental DNA metabarcoding: Transforming how we survey animal and plant communities. Molecular Ecology 26:5872–5895. https://doi.org/10.1111/mec.14350

Etnier, D. A., and W. C. Starnes. 1993. The Fishes of Tennessee. University of Tennessee Press, Knoxville.

Goldberg, C. S., C. R. Turner, K. Deiner, and others. 2016. Critical considerations for the application of environmental DNA methods to detect aquatic species. Methods in Ecology and Evolution 7:1299–1307. https://doi.org/10.1111/2041-210X.12595

Martin, M. 2011. Cutadapt removes adapter sequences from high-throughput sequencing reads. EMBnet.journal 17:10–12. https://doi.org/10.14806/ej.17.1.200

Miya, M., Y. Sato, T. Fukunaga, and others. 2015. MiFish, a set of universal PCR primers for metabarcoding environmental DNA from fishes: detection of more than 230 subtropical marine species. Royal Society Open Science 2:150088. https://doi.org/10.1098/rsos.150088

Mölder, F., K. P. Jablonski, B. Letcher, and others. 2021. Sustainable data analysis with Snakemake. F1000Research 10:33. https://doi.org/10.12688/f1000research.29032.2

Oksanen, J., G. L. Simpson, F. G. Blanchet, and others. 2024. vegan: Community Ecology Package. R package version 2.6-8. https://CRAN.R-project.org/package=vegan

Page, L. M., K. E. Bemis, T. E. Dowling, and others. 2023. Common and Scientific Names of Fishes from the United States, Canada, and Mexico, 8th edition. Special Publication 37. American Fisheries Society, Bethesda, Maryland.

Poff, N. L., and D. D. Hart. 2002. How dams vary and why it matters for the emerging science of dam removal. BioScience 52:659–668.

R Core Team. 2024. R: A Language and Environment for Statistical Computing. Version 4.4.2. R Foundation for Statistical Computing, Vienna. https://www.R-project.org/

Zhu, T., Y. Sato, T. Sado, M. Miya, and W. Iwasaki. 2023. MitoFish, MitoAnnotator, and MiFish Pipeline: Updates in 10 years. Molecular Biology and Evolution 40:msad035. https://doi.org/10.1093/molbev/msad035

#### Tables

**Table 1.** Sampling sites on Pruett Fork, Grainger County, Tennessee. Haskell Mill Dam stood at river kilometre 8.2.

| **Site** | **Position** | **River kilometre^(a)** | **Distance from dam (km)** | **Mean wetted width (m)^(b)** | **Habitat in 2024** |
|----------|--------------|-------------------------|----------------------------|-------------------------------|---------------------|
| U3       | Above dam    | 14.3                    | 6.1                        | 6.8                           | Riffle and pool     |
| U2       | Above dam    | 11.0                    | 2.8                        | 8.1                           | Riffle and run      |
| U1       | Above dam    | 8.6                     | 0.4                        | 17.5                          | Impounded           |
| D1       | Below dam    | 7.9                     | 0.3                        | 10.2                          | Riffle and run      |
| D2       | Below dam    | 5.4                     | 2.8                        | 11.6                          | Riffle and pool     |
| D3       | Below dam    | 2.1                     | 6.1                        | 13.9                          | Run and pool        |

^(a) Measured upstream from Norris Reservoir at full summer pool.

^(b) Mean of 10 transects, September 2024.

**Table 2.** Read pairs kept at each processing step for the 36 field samples from Pruett Fork (18 in 2024 and 18 in 2025). Haskell Mill Dam was removed between the two campaigns. Controls are not included.

[TABLE]

^(a) Demultiplexed read pairs from the MiSeq.

^(b) Pairs in which both primers were found and removed.

^(c) Pairs with no ambiguous bases and no more than two expected errors in either read.

^(d) Chimeric sequences and sequences outside 155 to 190 base pairs removed.

^(e) Assigned to a fish species or genus.

^(f) Highest count in any negative control on the same run subtracted for each sequence variant, then counts below 10 in a sample set to zero.

^(g) One 2024 sample (site U2, replicate B) excluded because fewer than 10,000 read pairs remained, leaving 17 samples in 2024 and 18 in 2025.

#### Figure captions

**Figure 1.** Pruett Fork and the six sampling sites. The inset shows the location in the Clinch River drainage, Tennessee.

**Figure 2.** Haskell Mill Dam from the left bank (a) on 10 September 2024, before removal, and (b) on 9 September 2025, ten months after removal.

**Figure 3.** Fish taxa detected by environmental DNA metabarcoding at six sites on Pruett Fork (a) in September 2024, before removal of Haskell Mill Dam, and (b) in September 2025, ten months after removal. Taxa are grouped by family. Sites run from upstream (U3) to downstream (D3), and the dashed line marks the position of the dam. Shading shows the number of field replicates in which a taxon was present: dark blue, three; light blue, two. Both count as detections. An open circle marks a taxon present in one replicate only, which does not meet our rule of at least two positive replicates and is not counted as a detection. White, not found. Usable replicates are the samples kept after filtering; U2 had only two in 2024, so a taxon had to be present in both. sp., species not resolved.

(picture: Grid of 37 fish taxa by six sites in 2024 and 2025, shaded by number of positive field replicates.)

## TableS2.xlsx

[Open the file](output/TableS2.xlsx) · Excel workbook, 37 KB

**Sheet: Legend**

| Table S2 | Fish taxa recorded by environmental DNA metabarcoding at six sites on Pruett Fork, Tennessee, before (September 2024) and after (September 2025) removal of Haskell Mill Dam, with the number of positive field replicates and read pairs. |
|---|---|
| Layout | The Data sheet has one row for each of the 37 taxa at each of the 6 sites in each of the 2 years (444 rows). Rows are in alphabetical order of family and taxon, then by year, then by site from upstream (U3) to downstream (D3). |
| Detection rule | A taxon was detected at a site in a year when at least two field replicates were positive. A replicate was positive when it contained at least one amplicon sequence variant (ASV) of the taxon with 10 or more read pairs after blank subtraction. |
| Read pairs | Final counts, after primer removal, quality filtering, denoising, merging, chimera removal, length filtering, taxonomic assignment, subtraction of reads found in negative controls and removal of counts below 10. Counts for all ASVs of a taxon were summed. |
| Excluded sample | Replicate B from site U2 in 2024 (PF24-U2-B) was excluded because fewer than 10,000 read pairs remained after processing. It is shown as NA, and U2 in 2024 has two usable replicates. |
| Rainbow Trout | Rainbow Trout was found in one replicate in each year and did not meet the detection rule at any site. |
| Controls and names | Negative and positive controls are not included. Common and scientific names follow the American Fisheries Society list, 8th edition (Page et al. 2023). |
| Column | Explanation |
| Family | Fish family. |
| Taxon | Scientific name of the species, or the genus followed by "sp." where the 12S rRNA fragment could not separate two species. |
| Common name | Common name. Two names separated by a slash are the two species that could not be separated. |
| Rank | Level of identification: species or genus. |
| Possible species | For taxa identified to genus, the species that shared the best database match. Blank for taxa identified to species. |
| Year | Sampling campaign: 2024 (before dam removal) or 2025 (after dam removal). |
| Site | Sampling site. U3, U2 and U1 are above the dam site and D1, D2 and D3 are below it. |
| Position | Position of the site relative to Haskell Mill Dam: Above dam or Below dam. |
| Usable replicates | Number of field replicates in the final data set for that site and year (3, or 2 for U2 in 2024). |
| Positive replicates | Number of usable replicates in which the taxon was present. |
| Result | Detected: two or more positive replicates. Below rule: one positive replicate, not counted as a detection. Not found: no positive replicates. |
| Read pairs, replicate A | Final read pairs of the taxon in field replicate A. |
| Read pairs, replicate B | Final read pairs of the taxon in field replicate B. NA, replicate excluded. |
| Read pairs, replicate C | Final read pairs of the taxon in field replicate C. |
| Read pairs, total | Sum of the read pairs in the usable replicates. |

**Sheet: Data**

| Family | Taxon | Common name | Rank | Possible species | Year | Site | Position | Usable replicates | Positive replicates | Result | Read pairs, replicate A | Read pairs, replicate B | Read pairs, replicate C | Read pairs, total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Catostomidae | Catostomus commersonii | White Sucker | species |   | 2024 | U3 | Above dam | 3 | 2 | Detected | 0 | 1592 | 2390 | 3982 |
| Catostomidae | Catostomus commersonii | White Sucker | species |   | 2024 | U2 | Above dam | 2 | 2 | Detected | 3966 | NA | 2524 | 6490 |
| Catostomidae | Catostomus commersonii | White Sucker | species |   | 2024 | U1 | Above dam | 3 | 3 | Detected | 2002 | 4612 | 1684 | 8298 |
| Catostomidae | Catostomus commersonii | White Sucker | species |   | 2024 | D1 | Below dam | 3 | 3 | Detected | 5918 | 5482 | 3686 | 15086 |
| Catostomidae | Catostomus commersonii | White Sucker | species |   | 2024 | D2 | Below dam | 3 | 2 | Detected | 775 | 0 | 531 | 1306 |
| Catostomidae | Catostomus commersonii | White Sucker | species |   | 2024 | D3 | Below dam | 3 | 0 | Not found | 0 | 0 | 0 | 0 |
| Catostomidae | Catostomus commersonii | White Sucker | species |   | 2025 | U3 | Above dam | 3 | 3 | Detected | 6137 | 5785 | 6484 | 18406 |
| Catostomidae | Catostomus commersonii | White Sucker | species |   | 2025 | U2 | Above dam | 3 | 2 | Detected | 1650 | 1188 | 0 | 2838 |
| Catostomidae | Catostomus commersonii | White Sucker | species |   | 2025 | U1 | Above dam | 3 | 3 | Detected | 2813 | 1164 | 1598 | 5575 |
| Catostomidae | Catostomus commersonii | White Sucker | species |   | 2025 | D1 | Below dam | 3 | 2 | Detected | 459 | 115 | 0 | 574 |
| Catostomidae | Catostomus commersonii | White Sucker | species |   | 2025 | D2 | Below dam | 3 | 3 | Detected | 2891 | 1158 | 2605 | 6654 |
| Catostomidae | Catostomus commersonii | White Sucker | species |   | 2025 | D3 | Below dam | 3 | 1 | Below rule | 0 | 0 | 36 | 36 |
| Catostomidae | Hypentelium nigricans | Northern Hog Sucker | species |   | 2024 | U3 | Above dam | 3 | 3 | Detected | 15786 | 9098 | 15754 | 40638 |
| Catostomidae | Hypentelium nigricans | Northern Hog Sucker | species |   | 2024 | U2 | Above dam | 2 | 2 | Detected | 8729 | NA | 5830 | 14559 |
| Catostomidae | Hypentelium nigricans | Northern Hog Sucker | species |   | 2024 | U1 | Above dam | 3 | 3 | Detected | 3901 | 1334 | 2413 | 7648 |
| Catostomidae | Hypentelium nigricans | Northern Hog Sucker | species |   | 2024 | D1 | Below dam | 3 | 3 | Detected | 2900 | 2888 | 1292 | 7080 |
| Catostomidae | Hypentelium nigricans | Northern Hog Sucker | species |   | 2024 | D2 | Below dam | 3 | 3 | Detected | 2799 | 3726 | 3029 | 9554 |
| Catostomidae | Hypentelium nigricans | Northern Hog Sucker | species |   | 2024 | D3 | Below dam | 3 | 3 | Detected | 5201 | 5848 | 4795 | 15844 |
| Catostomidae | Hypentelium nigricans | Northern Hog Sucker | species |   | 2025 | U3 | Above dam | 3 | 3 | Detected | 5519 | 6622 | 5655 | 17796 |
| Catostomidae | Hypentelium nigricans | Northern Hog Sucker | species |   | 2025 | U2 | Above dam | 3 | 3 | Detected | 3198 | 6008 | 4110 | 13316 |
| Catostomidae | Hypentelium nigricans | Northern Hog Sucker | species |   | 2025 | U1 | Above dam | 3 | 3 | Detected | 2877 | 1667 | 1783 | 6327 |
| Catostomidae | Hypentelium nigricans | Northern Hog Sucker | species |   | 2025 | D1 | Below dam | 3 | 3 | Detected | 6356 | 2516 | 6988 | 15860 |
| Catostomidae | Hypentelium nigricans | Northern Hog Sucker | species |   | 2025 | D2 | Below dam | 3 | 3 | Detected | 10033 | 7556 | 2884 | 20473 |
| Catostomidae | Hypentelium nigricans | Northern Hog Sucker | species |   | 2025 | D3 | Below dam | 3 | 3 | Detected | 6081 | 5171 | 2056 | 13308 |
| Catostomidae | Moxostoma sp. | Black/Golden Redhorse | genus | Moxostoma duquesnei and/or Moxostoma erythrurum | 2024 | U3 | Above dam | 3 | 0 | Not found | 0 | 0 | 0 | 0 |
| Catostomidae | Moxostoma sp. | Black/Golden Redhorse | genus | Moxostoma duquesnei and/or Moxostoma erythrurum | 2024 | U2 | Above dam | 2 | 0 | Not found | 0 | NA | 0 | 0 |
| Catostomidae | Moxostoma sp. | Black/Golden Redhorse | genus | Moxostoma duquesnei and/or Moxostoma erythrurum | 2024 | U1 | Above dam | 3 | 0 | Not found | 0 | 0 | 0 | 0 |
| Catostomidae | Moxostoma sp. | Black/Golden Redhorse | genus | Moxostoma duquesnei and/or Moxostoma erythrurum | 2024 | D1 | Below dam | 3 | 2 | Detected | 1941 | 0 | 932 | 2873 |
| Catostomidae | Moxostoma sp. | Black/Golden Redhorse | genus | Moxostoma duquesnei and/or Moxostoma erythrurum | 2024 | D2 | Below dam | 3 | 3 | Detected | 3129 | 3427 | 1856 | 8412 |
| Catostomidae | Moxostoma sp. | Black/Golden Redhorse | genus | Moxostoma duquesnei and/or Moxostoma erythrurum | 2024 | D3 | Below dam | 3 | 3 | Detected | 4973 | 5614 | 4954 | 15541 |
| Catostomidae | Moxostoma sp. | Black/Golden Redhorse | genus | Moxostoma duquesnei and/or Moxostoma erythrurum | 2025 | U3 | Above dam | 3 | 0 | Not found | 0 | 0 | 0 | 0 |
| Catostomidae | Moxostoma sp. | Black/Golden Redhorse | genus | Moxostoma duquesnei and/or Moxostoma erythrurum | 2025 | U2 | Above dam | 3 | 0 | Not found | 0 | 0 | 0 | 0 |
| Catostomidae | Moxostoma sp. | Black/Golden Redhorse | genus | Moxostoma duquesnei and/or Moxostoma erythrurum | 2025 | U1 | Above dam | 3 | 3 | Detected | 3589 | 4601 | 5743 | 13933 |
| Catostomidae | Moxostoma sp. | Black/Golden Redhorse | genus | Moxostoma duquesnei and/or Moxostoma erythrurum | 2025 | D1 | Below dam | 3 | 3 | Detected | 4960 | 4874 | 7213 | 17047 |
| Catostomidae | Moxostoma sp. | Black/Golden Redhorse | genus | Moxostoma duquesnei and/or Moxostoma erythrurum | 2025 | D2 | Below dam | 3 | 3 | Detected | 4411 | 3405 | 3987 | 11803 |
| Catostomidae | Moxostoma sp. | Black/Golden Redhorse | genus | Moxostoma duquesnei and/or Moxostoma erythrurum | 2025 | D3 | Below dam | 3 | 3 | Detected | 1333 | 1249 | 659 | 3241 |
| Centrarchidae | Ambloplites rupestris | Rock Bass | species |   | 2024 | U3 | Above dam | 3 | 0 | Not found | 0 | 0 | 0 | 0 |
| Centrarchidae | Ambloplites rupestris | Rock Bass | species |   | 2024 | U2 | Above dam | 2 | 2 | Detected | 5268 | NA | 6420 | 11688 |
| Centrarchidae | Ambloplites rupestris | Rock Bass | species |   | 2024 | U1 | Above dam | 3 | 2 | Detected | 1382 | 1789 | 0 | 3171 |
| Centrarchidae | Ambloplites rupestris | Rock Bass | species |   | 2024 | D1 | Below dam | 3 | 3 | Detected | 6351 | 1940 | 1729 | 10020 |
| Centrarchidae | Ambloplites rupestris | Rock Bass | species |   | 2024 | D2 | Below dam | 3 | 3 | Detected | 6705 | 5114 | 3201 | 15020 |
| Centrarchidae | Ambloplites rupestris | Rock Bass | species |   | 2024 | D3 | Below dam | 3 | 3 | Detected | 2661 | 3204 | 1483 | 7348 |
| Centrarchidae | Ambloplites rupestris | Rock Bass | species |   | 2025 | U3 | Above dam | 3 | 2 | Detected | 0 | 1027 | 1675 | 2702 |
| Centrarchidae | Ambloplites rupestris | Rock Bass | species |   | 2025 | U2 | Above dam | 3 | 3 | Detected | 2314 | 2853 | 1982 | 7149 |
| Centrarchidae | Ambloplites rupestris | Rock Bass | species |   | 2025 | U1 | Above dam | 3 | 3 | Detected | 1071 | 1276 | 2568 | 4915 |
| Centrarchidae | Ambloplites rupestris | Rock Bass | species |   | 2025 | D1 | Below dam | 3 | 3 | Detected | 2728 | 1420 | 6174 | 10322 |
| Centrarchidae | Ambloplites rupestris | Rock Bass | species |   | 2025 | D2 | Below dam | 3 | 3 | Detected | 2133 | 3158 | 1466 | 6757 |
| Centrarchidae | Ambloplites rupestris | Rock Bass | species |   | 2025 | D3 | Below dam | 3 | 3 | Detected | 4224 | 6365 | 1227 | 11816 |
| Centrarchidae | Lepomis auritus | Redbreast Sunfish | species |   | 2024 | U3 | Above dam | 3 | 0 | Not found | 0 | 0 | 0 | 0 |
| Centrarchidae | Lepomis auritus | Redbreast Sunfish | species |   | 2024 | U2 | Above dam | 2 | 2 | Detected | 1646 | NA | 1613 | 3259 |
| Centrarchidae | Lepomis auritus | Redbreast Sunfish | species |   | 2024 | U1 | Above dam | 3 | 3 | Detected | 4961 | 4041 | 6773 | 15775 |
| Centrarchidae | Lepomis auritus | Redbreast Sunfish | species |   | 2024 | D1 | Below dam | 3 | 3 | Detected | 1791 | 2537 | 1060 | 5388 |
| Centrarchidae | Lepomis auritus | Redbreast Sunfish | species |   | 2024 | D2 | Below dam | 3 | 3 | Detected | 987 | 1279 | 635 | 2901 |
| Centrarchidae | Lepomis auritus | Redbreast Sunfish | species |   | 2024 | D3 | Below dam | 3 | 3 | Detected | 6581 | 4670 | 1201 | 12452 |
| Centrarchidae | Lepomis auritus | Redbreast Sunfish | species |   | 2025 | U3 | Above dam | 3 | 1 | Below rule | 254 | 0 | 0 | 254 |
| Centrarchidae | Lepomis auritus | Redbreast Sunfish | species |   | 2025 | U2 | Above dam | 3 | 3 | Detected | 3575 | 5040 | 5964 | 14579 |
| Centrarchidae | Lepomis auritus | Redbreast Sunfish | species |   | 2025 | U1 | Above dam | 3 | 3 | Detected | 4027 | 2847 | 6061 | 12935 |
| Centrarchidae | Lepomis auritus | Redbreast Sunfish | species |   | 2025 | D1 | Below dam | 3 | 3 | Detected | 3665 | 1829 | 2662 | 8156 |
| Centrarchidae | Lepomis auritus | Redbreast Sunfish | species |   | 2025 | D2 | Below dam | 3 | 3 | Detected | 1556 | 1066 | 1130 | 3752 |

… (385 more rows in the original file)
