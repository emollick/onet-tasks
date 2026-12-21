# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DS-REQ-0117\_mutant\_finder\_v1.2.docx

[Open the file](inputs/DS-REQ-0117_mutant_finder_v1.2.docx) · Word document, 38 KB

#### Mutant finder: what the users need

Cuyamaca Cereal Genetics, Inc. \| Data Systems \| DS-REQ-0117, version 1.2, 25 November 2026

From the meeting of 19 November. Present: Kelly Fontenot, Justin Flores, Mason Howell, Wei Tran, Dakota Hanson (by phone from Brawley), Curtis Marquez. Version 1.2 adds items 9 and 15.

##### Why

The Jacumba mutant population (JMP) has been sequenced and the calls are in, but only Data Systems can get at them. People send a message, wait a day and get a spreadsheet. The finder lets a breeder or a bench scientist ask for themselves. This first release covers the trait panel. The whole exome follows on a server once IT has one.

##### Where it runs

**1.** One HTML file, opened by double-click in Chrome or Edge. No install, no server, no web fonts or libraries fetched from outside. The Brawley field station has no dependable connection.

**2.** It goes out by email and on USB stick, so 15 MB at the most.

**3.** A query should answer in about a second on the standard field laptop (8 GB memory, 1366 x 768 screen).

##### What people search by

**4.** Gene: by symbol, by any of the aliases people use, or by gene ID. Upper and lower case should not matter. "SBE2a", "SBE2a-A1" and "SBE-A2a" styles all turn up in emails; the first two must work, the third would be nice. Where a name could mean more than one gene, show the choices.

**5.** Line number.

**6.** Region: chromosome, start and end as a person would type or paste them from the genome browser.

**7.** Protein or coding change, the way people write it: W112\*, W112X, p.Trp112Ter, c.336G\>A. Old notebooks and papers do not always number from the same transcript we do, so never return the wrong residue without comment.

**8.** A pasted list of genes, with one summary row for each gene copy.

##### What comes back

**9.** For each hit: line, gene copy (A or B), position, what the mutation does to the gene, zygosity, read support, and the seed position. Both copies of a gene are shown together, because in durum one rarely matters without the other.

**10.** A drawing of the gene to scale, exons and introns, with the mutations on it. Mason: "I want to see where it hits before I read a table."

**11.** Knockouts. Justin: "When I ask for knockouts I am going to spend a season and a row on what you give me. Show me the ones where I can count on having no working protein. If there are others that might be, show them, but apart, and tell me in a few words why they are apart."

**12.** Seed: what is in the packet, whether it can be released, and how many seeds to sow to have 95% confidence of at least one plant homozygous for the mutation. Let the user change the 95%.

**13.** The result can be saved as a CSV, and a link or a copied address brings the same query back.

**14.** The release of the calls, the annotation and the stock count shown on the page.

##### Keeping it going

**15.** Release 4 of the calls is due in February. Somebody in Data Systems must be able to rebuild the page from a new set of files with one command.

##### Not in this release

Log-in, ordering seed through the page, primers, phenotype scores, small insertions and deletions.

## JMP\_release\_notes\_r3.pdf

[Open the file](inputs/JMP_release_notes_r3.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Jacumba mutant population (JMP): data release notes, r3
Cuyamaca Cereal Genetics, Inc., San Diego, CA. DS-REL-0094. Calls dated 6 November 2026. Trait-panel extract
cut 12 November 2026.
1. The population
Jacumba is our own desert durum cultivar (Triticum turgidum subsp. durum, AABB, 2n = 4x = 28), inbred for nine
generations before treatment. Seed was soaked in 0.7% ethyl methanesulfonate (EMS) in 2019 to 2021. Each
treated seed gave one M1 plant, which was selfed. One M2 plant was grown from each M1 plant, and DNA was
taken from that single M2 plant. The line number (JM0001 to JM1536) belongs to the M2 plant. When the last
plates were filled in 2021 there were not enough M1 plants, and for some of the lines JM0961 to JM1056 two M2
plants were taken from one M1 plant. The M1 plant of every line is in the seed stock workbook.
M3 seed is the selfed seed of the sequenced M2 plant. M4 seed is a bulk increase: about 30 M3 plants per line were
grown from M3 seed, bagged, and harvested together in equal amounts. Nothing was genotyped or selected on the
way. A packet holds one or the other, as shown in the stock workbook.
2. Sequencing and calling
Exome capture, 2 x 150 bp reads. Reads were mapped to the whole Jacumba v2.1 assembly, A and B subgenomes
together, and kept at mapping quality 20 or better. Because the reference is Jacumba itself, the reference base is the
untreated parent. A heterozygous call needs at least 5 reads carrying the change and a homozygous call at least 3.
Those are the only filters applied in r3. Median depth over the panel is about 25 reads. Single-base changes only;
insertions and deletions are not in r3. The calls have not been annotated.
3. What is in the extract
The trait panel: 273 genes in 140 homoeologous groups. The sequence for each gene runs from 1,000 bp upstream
of the annotated transcript to 500 bp downstream, and the calls cover the same intervals. All coordinates are on v2.1
chromosomes, 1-based, both ends included.
File
Contents
jacumba_v2.1_targets.fa.gz
One record per gene, forward strand of the chromosome. Header:
chromosome:start-end, then gene ID.
jacumba_v2.1.2_targets.gff3.gz
Gene models, annotation 2.1.2. Some genes have more than one transcript (.1, .2); all
are supported by full-length cDNA from developing grain. tag=canonical marks the
transcript used for numbering. Pseudogenes have no CDS.
jmp_calls_r3_2026-11-06.tsv.gz
One row per line and position. ref and alt are given on the forward strand. gt: 1/1
homozygous, 0/1 heterozygous. Heterozygous calls close enough to share read pairs
are phased: they carry the same number in ps, and the side of the bar (0|1 or 1|0) says
which chromosome copy has the change. ref_dp and alt_dp are read counts.
gene_groups.csv
Symbol, aliases, description and the A-genome and B-genome gene of each group.
Group membership rests on synteny and sequence, checked by hand by W. Tran.
Genes without a trait symbol have the group number only.
4. Names
A suffix gives the gene copy: SBE2a-A1 is the A-genome copy of SBE2a and SBE2a-B1 the B-genome copy. People
also drop the hyphenated number (Wx-B1 for the B copy of Wx-1, NAM-A1 for the A copy of NAM-1).
5. Earlier releases
r1 (March 2024) and r2 (May 2025) were called on assembly v1.0 and covered 960 lines. Their positions do not apply
here. The spreadsheet that circulated in 2025 was made from r2.

--- page 2 of 2 ---
Questions: Wei Tran (gene models, groups), Curtis Marquez (seed). Prepared by Data Systems.
```

## JMP\_seed\_stock\_2026-11-23.xlsx

[Open the file](inputs/JMP_seed_stock_2026-11-23.xlsx) · Excel workbook, 81 KB

**Sheet: Seed stock**

| JMP seed stock, Store 2 (4 C) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Counted 2026-11-23 / C. Marquez |   |   |   |   |   |   |   |   |   |
| Line | M1 plant | Seed gen. | Harvest | Seeds on hand | Germ. % | Germ. test | Drawer | Status | Remarks |
| JM0001 | JM1-00001 | M4 | 2023-05 | 250 | 90 | 2026-03-18 | A-01 | OK | re-threshed 2025 |
| JM0002 | JM1-00003 | M4 | 2023-05 | 299 | 85 | 2026-03-17 | A-01 | OK |   |
| JM0003 | JM1-00004 | M4 | 2023-05 | 262 | 95 | 2026-03-03 | A-01 | OK |   |
| JM0004 | JM1-00005 | M3 | 2022-06 | 78 | 94 | 2026-02-27 | A-01 | OK | late heading |
| JM0005 | JM1-00007 | M4 | 2025-06 | 366 | 87 | 2026-02-09 | A-01 | OK | packet split, see drawer card |
| JM0006 | JM1-00008 | M3 | 2022-06 | 265 | 91 | 2026-10-25 | A-01 | OK |   |
| JM0007 | JM1-00010 | M4 | 2023-05 | 333 | 82 | 2026-02-02 | A-01 | OK |   |
| JM0008 | JM1-00011 | M4 | 2025-06 | 171 | 85 | 2026-10-02 | A-01 | OK | short |
| JM0009 | JM1-00012 | M4 | 2024-06 | 614 | 94 | 2026-02-02 | A-02 | OK |   |
| JM0010 | JM1-00013 | M4 | 2024-06 | 163 | 95 | 2026-02-28 | A-02 | OK | late heading |
| JM0011 | JM1-00014 | M3 | 2021-06 | 55 | 92 | 2026-10-19 | A-02 | OK |   |
| JM0012 | JM1-00016 | M4 | 2024-06 | 348 | 91 | 2026-10-10 | A-02 | OK |   |
| JM0013 | JM1-00017 | M4 | 2025-06 | 144 | 99 | 2026-03-22 | A-02 | OK |   |
| JM0014 | JM1-00018 | M3 | 2021-06 | 137 | 91 | 2026-10-07 | A-02 | OK | awned |
| JM0015 | JM1-00019 | M4 | 2024-06 | 632 | 85 | 2026-03-25 | A-02 | OK |   |
| JM0016 | JM1-00020 | M3 | 2022-06 | 94 | 99 | 2026-10-17 | A-02 | OK | re-threshed 2025 |
| JM0017 | JM1-00021 | M4 | 2025-06 | 485 | 99 | 2026-02-05 | A-03 | OK |   |
| JM0018 | JM1-00022 | M3 | 2021-06 | 199 | 86 | 2026-02-21 | A-03 | OK | packet split, see drawer card |
| JM0019 | JM1-00023 | M4 | 2025-06 | 357 | 84 | 2026-09-03 | A-03 | OK | packet split, see drawer card |
| JM0020 | JM1-00025 | M3 | 2022-06 | 251 | 78 | 2026-10-13 | A-03 | OK |   |
| JM0021 | JM1-00026 | M4 | 2025-06 | 344 | 85 | 2026-09-27 | A-03 | OK | awned |
| JM0022 | JM1-00027 | M4 | 2025-06 | 301 | 90 | 2026-09-11 | A-03 | OK | re-threshed 2025 |
| JM0023 | JM1-00028 | M4 | 2025-06 | 169 | 95 | 2026-02-07 | A-03 | OK | recounted |
| JM0024 | JM1-00029 | M4 | 2024-06 | 420 | 86 | 2026-03-17 | A-03 | OK |   |
| JM0025 | JM1-00031 | M4 | 2024-06 | 395 | 85 | 2026-10-10 | A-04 | OK |   |
| JM0026 | JM1-00032 | M3 | 2021-06 | 139 | 92 | 2026-10-14 | A-04 | OK |   |
| JM0027 | JM1-00033 | M4 | 2024-06 | 400 | 97 | 2026-10-16 | A-04 | OK | late heading |
| JM0028 | JM1-00034 | M4 | 2023-05 | 490 | 80 | 2026-09-10 | A-04 | OK | recounted |
| JM0029 | JM1-00035 | M3 | 2021-06 | 443 | 91 | 2026-09-20 | A-04 | OK |   |
| JM0030 | JM1-00036 | M4 | 2023-05 | 187 | 89 | 2026-02-16 | A-04 | OK |   |
| JM0031 | JM1-00037 | M4 | 2024-06 | 718 | 89 | 2026-02-17 | A-04 | OK |   |
| JM0032 | JM1-00038 | M4 | 2025-06 | 0 | 85 | 2026-10-01 | A-04 | EXHAUSTED | last of packet sown Jan 2025 |
| JM0033 | JM1-00040 | M3 | 2022-06 | 77 | 82 | 2026-03-19 | A-05 | OK |   |
| JM0034 | JM1-00042 | M4 | 2023-05 | 474 | 90 | 2026-03-27 | A-05 | OK | packet split, see drawer card |
| JM0035 | JM1-00043 | M4 | 2024-06 | 212 | 85 | 2026-10-23 | A-05 | OK | recounted |
| JM0036 | JM1-00044 | M4 | 2024-06 | 281 | 99 | 2026-03-04 | A-05 | OK | short |
| JM0037 | JM1-00045 | M4 | 2024-06 | 103 | 82 | 2026-09-08 | A-05 | OK |   |
| JM0038 | JM1-00046 | M4 | 2024-06 | 476 | 88 | 2026-02-07 | A-05 | OK | waxy spike |
| JM0039 | JM1-00048 | M4 | 2023-05 | 378 | 80 | 2026-09-16 | A-05 | OK |   |
| JM0040 | JM1-00049 | M4 | 2023-05 | 284 | 82 | 2026-02-27 | A-05 | OK | re-threshed 2025 |
| JM0041 | JM1-00050 | M3 | 2022-06 | 349 | 81 | 2026-10-02 | A-06 | OK |   |
| JM0042 | JM1-00051 | M3 | 2021-06 | 42 | 85 | 2026-09-27 | A-06 | OK | recounted |
| JM0043 | JM1-00053 | M4 | 2025-06 | 276 | 88 | 2026-03-23 | A-06 | OK |   |
| JM0044 | JM1-00054 | M4 | 2023-05 | 638 | 84 | 2026-02-10 | A-06 | OK | awned |
| JM0045 | JM1-00055 | M4 | 2023-05 | 174 | 96 | 2026-02-17 | A-06 | OK | awned |
| JM0046 | JM1-00056 | M4 | 2023-05 | 184 | 84 | 2026-03-25 | A-06 | OK | late heading |
| JM0047 | JM1-00057 | M4 | 2024-06 | 184 | 88 | 2026-02-07 | A-06 | OK | short |
| JM0048 | JM1-00058 | M3 | 2022-06 | 179 | 84 | 2026-09-20 | A-06 | OK | short |
| JM0049 | JM1-00060 | M4 | 2025-06 | 372 | 99 | 2026-02-03 | A-07 | OK | late heading |
| JM0050 | JM1-00061 | M3 | 2021-06 | 528 | 99 | 2026-03-24 | A-07 | OK |   |
| JM0051 | JM1-00063 | M4 | 2023-05 | 456 | 82 | 2026-02-08 | A-07 | OK |   |
| JM0052 | JM1-00064 | M3 | 2021-06 | 169 | 90 | 2026-10-07 | A-07 | OK |   |
| JM0053 | JM1-00065 | M4 | 2024-06 | 234 | 86 | 2026-02-07 | A-07 | OK |   |
| JM0054 | JM1-00067 | M4 | 2024-06 | 329 | 83 | 2026-10-25 | A-07 | OK | small seed |
| JM0055 | JM1-00068 | M4 | 2023-05 | 413 | 85 | 2026-02-13 | A-07 | OK | recounted |
| JM0056 | JM1-00070 | M4 | 2023-05 | 293 | 98 | 2026-02-01 | A-07 | OK | awned |
| JM0057 | JM1-00071 | M4 | 2025-06 | 475 | 98 | 2026-09-24 | A-08 | OK |   |

… (1,479 more rows in the original file)

**Sheet: Store rules**

- Store 2 rules (rev. 2026-03)
- 1. No withdrawal may leave a packet with fewer than 40 seeds. Below that the line is regrown first; allow one season.
- 2. HOLD lines do not leave the store until the hold is cleared.
- 3. EXHAUSTED means no seed. Regrow requests go to W. Peterson.
- 4. Germ. % is from 50 seeds on paper at 20 C, 7 days.
- 5. Seed gen. is the generation of the seed in the packet, not of the plant that was sequenced.
- 6. Withdrawals are booked by C. Marquez, 48 h notice.

## gene\_groups.csv

[Open the file](inputs/gene_groups.csv) · CSV table, 12 KB

| group\_id | symbol | aliases | description | A\_copy | B\_copy | comment |
|---|---|---|---|---|---|---|
| HG001 | SBE2a | SBEIIa;Sbe2a;sbeIIa;BE2a | starch branching enzyme IIa | TdJAC.2A02G570420 | TdJAC.2B02G202420 |   |
| HG002 | Lpx-1 | LOX1;Lpx1;lipoxygenase-1 | lipoxygenase 1, seed-expressed | TdJAC.4A02G517300 | TdJAC.4B02G338400 | B copy is a pseudogene in Jacumba |
| HG003 | GW2 | TaGW2;GW-2 | RING-type E3 ubiquitin ligase, grain width and weight | TdJAC.6A02G365900 | TdJAC.6B02G067520 |   |
| HG004 | PPO-1 | PPO1;Ppo1;PPO33 locus | polyphenol oxidase 1, seed | TdJAC.2A02G078420 | TdJAC.2B02G406560 |   |
| HG005 | ASN2 | AsnS2;TaASN2 | asparagine synthetase 2, grain-expressed | TdJAC.3A02G270980 | TdJAC.3B02G230620 |   |
| HG006 | NAM-1 | GPC;GPC-1;Gpc1;NAM1 | NAC transcription factor, grain protein content and senescence | TdJAC.6A02G522260 | TdJAC.6B02G133280 | B copy is a pseudogene in Jacumba |
| HG007 | SSIIa | Sgp-1;SGP1;SSII-1;SS2a | starch synthase IIa (starch granule protein 1) | TdJAC.7A02G164380 | TdJAC.7B02G429340 |   |
| HG008 | Mlo-1 | MLO;TaMlo1 | seven-transmembrane MLO protein, powdery mildew susceptibility | TdJAC.5A02G040740 | TdJAC.4B02G480540 |   |
| HG009 | VRN1 | VRN-1;AP1-like;WAP1 | MADS-box transcription factor, vernalization response | TdJAC.5A02G201100 | TdJAC.5B02G273240 |   |
| HG010 | SBE2b | SBEIIb;Sbe2b | starch branching enzyme IIb | TdJAC.2A02G603240 | TdJAC.2B02G605820 |   |
| HG011 | SBE1 | SBEI;Sbe1 | starch branching enzyme I | TdJAC.7A02G152440 | TdJAC.7B02G013740 |   |
| HG012 | SSIIIa | SSIII;SS3a | starch synthase IIIa | TdJAC.1A02G135400 | TdJAC.1B02G335040 |   |
| HG013 | Wx-1 | Waxy;GBSSI;GBSS1;Wx | granule-bound starch synthase I | TdJAC.7A02G080900 | TdJAC.4A02G579600 |   |
| HG014 | Psy-1 | Psy1;PSY1 | phytoene synthase 1, endosperm pigment | TdJAC.7A02G420780 | TdJAC.7B02G417360 |   |
| HG015 | Psy-2 | Psy2;PSY2 | phytoene synthase 2 | TdJAC.5A02G369720 | TdJAC.5B02G328120 |   |
| HG016 | VRN3 | FT1;VRN-3;TaFT | FT-like florigen, flowering time | TdJAC.7A02G046800 | TdJAC.7B02G089340 |   |
| HG017 | PDS | Pds1;PDS1 | phytoene desaturase | TdJAC.4A02G108560 | TdJAC.4B02G525560 |   |
| HG018 | TGW6 | TaTGW6 | indole-3-acetic acid-glucose hydrolase, thousand-grain weight | TdJAC.3A02G014920 | TdJAC.3B02G189160 | B copy is a pseudogene in Jacumba |
| HG019 | CKX6 | CKX6-1;TaCKX6 | cytokinin oxidase/dehydrogenase 6 | TdJAC.3A02G031540 | TdJAC.3B02G480500 |   |
| HG020 | HKT1;5 | HKT1-5;Kna1-like;Nax2-like | sodium transporter HKT1;5 | TdJAC.5A02G430040 | TdJAC.5B02G298000 |   |
| HG021 | Lpx-2 | LOX2 | lipoxygenase 2 | TdJAC.5A02G383620 | TdJAC.5B02G327260 |   |
| HG022 | Lpx-3 | LOX3 | lipoxygenase 3 | TdJAC.4A02G393740 | TdJAC.4B02G395280 |   |
| HG023 | PPO-2 | PPO2;Ppo2 | polyphenol oxidase 2 | TdJAC.2A02G509680 | TdJAC.2B02G072920 |   |
| HG024 | ASN1 | AsnS1 | asparagine synthetase 1 | TdJAC.5A02G493080 | TdJAC.5B02G178600 |   |
| HG025 | ZDS | Zds1 | zeta-carotene desaturase | TdJAC.2A02G591200 | TdJAC.2B02G259700 |   |
| HG026 | LCYE | e-LCY;LYCE | lycopene epsilon-cyclase | TdJAC.3A02G224320 | TdJAC.3B02G495400 |   |
| HG027 | LCYB | b-LCY | lycopene beta-cyclase | TdJAC.6A02G484960 | TdJAC.6B02G187480 |   |
| HG028 | HYD1 | BCH1;HYD-1 | beta-carotene hydroxylase 1 | TdJAC.2A02G068000 | TdJAC.2B02G403340 |   |
| HG029 | HYD2 | BCH2;HYD-2 | beta-carotene hydroxylase 2 | TdJAC.5A02G236380 | TdJAC.4B02G127420 |   |
| HG030 | AGPL1 | AGP-L;Sh2 | ADP-glucose pyrophosphorylase, large subunit | TdJAC.1A02G593540 | TdJAC.1B02G204840 |   |
| HG031 | AGPS1 | AGP-S;Bt2 | ADP-glucose pyrophosphorylase, small subunit | TdJAC.7A02G020460 | TdJAC.7B02G471440 |   |
| HG032 | ISA1 | Isa-1;Su1 | isoamylase 1 | TdJAC.7A02G597000 | TdJAC.7B02G149440 |   |
| HG033 | GASR7 | GW6L | gibberellin-regulated GASA/GAST protein 7, grain length | TdJAC.7A02G413000 | TdJAC.7B02G128800 |   |
| HG034 | CWI-1 | CWI;TaCwi1 | cell wall invertase 1 | TdJAC.2A02G524860 | TdJAC.2B02G447380 |   |
| HG035 | SUS2 | Sus2;SuSy2 | sucrose synthase 2 | TdJAC.2A02G236840 | TdJAC.2B02G277080 |   |
| HG036 | GS5 | TaGS5 | serine carboxypeptidase, grain size | TdJAC.3A02G353200 | TdJAC.3B02G138680 |   |
| HG037 | Rht-1 | Rht1;GAI;RHT-1 | DELLA protein, gibberellin response and plant height | TdJAC.4A02G459300 | TdJAC.4B02G103600 |   |
| HG038 | Ppd-1 | PRR37;Ppd1 | pseudo-response regulator 37, photoperiod response | TdJAC.2A02G373580 | TdJAC.2B02G046320 |   |
| HG039 | PHYB | PhyB | phytochrome B | TdJAC.4A02G133720 | TdJAC.4B02G293480 |   |
| HG040 | PHYC | PhyC | phytochrome C | TdJAC.5A02G209480 | TdJAC.5B02G134460 |   |
| HG041 | ELF3 | Eps-1;Elf3 | early flowering 3 | TdJAC.1A02G032720 | TdJAC.1B02G094600 |   |
| HG042 | LUX | Pcl1;WPCL1 | LUX ARRHYTHMO, MYB transcription factor | TdJAC.3A02G516960 | TdJAC.3B02G574780 |   |
| HG043 | FUL2 | AGL-FUL2 | MADS-box transcription factor FUL2 | TdJAC.2A02G422400 | TdJAC.2B02G299080 |   |
| HG044 | FUL3 | AGL-FUL3 | MADS-box transcription factor FUL3 | TdJAC.2A02G080060 | TdJAC.2B02G322500 |   |
| HG045 | SVP1 | SVP-1;VRT-2-like | MADS-box transcription factor SVP1 | TdJAC.6A02G570600 | TdJAC.6B02G125260 |   |
| HG046 | TB1 | TEOSINTE BRANCHED1 | TCP transcription factor, tillering and spike branching | TdJAC.4A02G424820 | TdJAC.4B02G577880 |   |
| HG047 | MFT | Phs1;TaPHS1 | MOTHER OF FT AND TFL1, pre-harvest sprouting | TdJAC.3A02G288300 | TdJAC.3B02G028980 |   |
| HG048 | MKK3 | Phs-A1 candidate;TaMKK3 | mitogen-activated protein kinase kinase 3, seed dormancy | TdJAC.4A02G573740 | TdJAC.5B02G060120 |   |
| HG049 | EDR1 | Edr1 | enhanced disease resistance 1, MAPKKK | TdJAC.7A02G332920 | TdJAC.7B02G028340 |   |
| HG050 | PMR5 | Pmr5 | powdery mildew resistance 5-like | TdJAC.6A02G160220 | TdJAC.6B02G421980 |   |
| HG051 | SOS1 | NHX7 | plasma membrane Na+/H+ antiporter | TdJAC.3A02G145420 | TdJAC.3B02G390880 |   |
| HG052 | DREB1 | Dreb1;DREB-1 | dehydration-responsive element-binding protein 1 | TdJAC.3A02G252680 | TdJAC.3B02G502060 |   |
| HG053 | NRT2.1 | NRT2 | high-affinity nitrate transporter 2.1 | TdJAC.6A02G563500 | TdJAC.6B02G076360 |   |
| HG054 | GS2 | GLN2 | glutamine synthetase 2, plastidic | TdJAC.2A02G477600 | TdJAC.2B02G157760 |   |
| HG055 | Fd-GOGAT | GOGAT;Fd-GOGAT1 | ferredoxin-dependent glutamate synthase | TdJAC.2A02G267280 | TdJAC.2B02G139620 |   |
| HG056 | SPA | Spa | storage protein activator, bZIP | TdJAC.1A02G490900 | TdJAC.1B02G307700 |   |
| HG057 | PBF | WPBF;PBF1 | prolamin-box binding factor, DOF | TdJAC.5A02G507820 | TdJAC.5B02G183020 |   |
| HG058 | PDI | PDIL1-1 | protein disulfide isomerase | TdJAC.4A02G535880 | TdJAC.4B02G503520 |   |
| HG059 | ALMT1 | Almt1 | aluminium-activated malate transporter 1 | TdJAC.4A02G055520 | TdJAC.4B02G054160 |   |

… (81 more rows in the original file)

## jacumba\_v2.1.2\_targets.gff3.gz

[Open the file](inputs/jacumba_v2.1.2_targets.gff3.gz) · GZ file, 57 KB

GZ file (57 KB).

## jacumba\_v2.1\_targets.fa.gz

[Open the file](inputs/jacumba_v2.1_targets.fa.gz) · GZ file, 477 KB

GZ file (477 KB).

## jmp\_calls\_r3\_2026-11-06.tsv.gz

[Open the file](inputs/jmp_calls_r3_2026-11-06.tsv.gz) · GZ file, 577 KB

GZ file (577 KB).

## request\_queue\_2026-12-03.xlsx

[Open the file](inputs/request_queue_2026-12-03.xlsx) · Excel workbook, 6 KB

**Sheet: Queue**

| No. | Received | From | Request | Answered |
|---|---|---|---|---|
| 1 | 2026-11-20 | Mason Howell | SBE2a double null for the high-amylose line. Give me one A-copy line and one B-copy line to cross, from seed we can actually draw. And how many F2 plants must I genotype to be 95% sure of at least one that is homozygous for both? |   |
| 2 | 2026-11-20 | Mason Howell | Lipoxygenase, for pasta colour. How many lines have lost Lpx-1, which one do I start from, and do I have to stack anything on top of it? |   |
| 3 | 2026-11-20 | Justin Flores | GW2-A1. The reviewer wants three independent knockouts showing the grain-width effect. Which three do I grow? |   |
| 4 | 2026-11-23 | Mason Howell | PPO-A1. JM1513 is homozygous, sits on a splice site and there is a mountain of seed, so I want to bulk it for the browning trial. Good to go? If something else is better, say which. |   |
| 5 | 2026-11-23 | Wei Tran | ASN2-A1 knockouts for the acrylamide work, best first. JM1414 was top of the list in the old spreadsheet. |   |
| 6 | 2026-11-24 | Wei Tran | From my old notebook, NAM-A1: W112X, p.(Arg203Ter), Q315\*. Which line is each one, and is it a real knockout? |   |
| 7 | 2026-11-24 | Mason Howell | Sgp-1, A copy and B copy. Best single line for each. I would like them homozygous already if we have that. |   |
| 8 | 2026-11-30 | Dakota Hanson | Mildew nursery, Mlo-1: JM0725, JM0519 and JM0790. How many seeds of each do I sow to be 95% sure of at least one plant homozygous for the Mlo-1 mutation, and will the store release that many? |   |
| 9 | 2026-12-01 | Wei Tran | Every change we have in the VRN-A1 promoter piece in wei\_tran\_VRN-A1\_region.bed. Line, position, change, zygosity. |   |
| 10 | 2026-12-01 | Justin Flores | For the winter crossing meeting: Psy, Wx, FT1, GPC, PDS, TGW6, CKX6, HKT1;5. For each A and B copy, how many lines carry a premature stop I can rely on, and their numbers. Stops only, leave splice sites out of the count. |   |
| 11 | 2026-12-02 | Dakota Hanson | JM0673 is stunted in the Brawley row. List everything it carries in the panel genes and tell me whether it has lost any of them outright. |   |
| 12 | 2026-12-03 | Raymond Perry | I have one 18-cell insert left in the January crossing tray, one seed per cell. Targets are double nulls (no working A or B copy) for SBE2a, Lpx-1, Sgp-1 and GW2. For every parent I need 95% confidence of at least one plant already homozygous for the knockout. Tell me which lines and how many cells … |   |

## wei\_tran\_VRN-A1\_region.bed

[Open the file](inputs/wei_tran_VRN-A1_region.bed) · BED file, 1 KB

```
5A	217025129	217025629	VRN-A1_prom500
```
