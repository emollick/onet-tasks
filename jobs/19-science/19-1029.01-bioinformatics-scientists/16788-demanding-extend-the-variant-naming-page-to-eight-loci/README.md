# Extend the variant-naming page to eight loci

[All jobs](../../../README.md) › [Science](../../README.md) › [Bioinformatics Scientists](../README.md) › demanding assignment for O\*NET task 16788

> **O\*NET task:** Create or modify web-based bioinformatics tools.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Extend a lab's web page so it names DNA variants and calls results for dogs at eight genes, then find which issued certificates need amending. |
|:---|:---|
| Employer (invented) | Blendon Veterinary Genetics Laboratory, Columbus, OH |
| To hand over | Single-file web page, two CSV exports, Excel amendment list and two-page Word note |
| Time a person needs from scratch | **36 hours** (three estimates: 36, 36, 40) |
| Left for a person after the AI | **20 minutes**, so 99.1% of a person's time is saved (three judges: 20 minutes, 20 minutes, 25 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 25 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Deborah Wells, Director of Bioinformatics, Blendon Veterinary Genetics Laboratory  
> **To:** Linh Freeman  
> **Date:** Tuesday, October 13, 2026  
> **Subject:** VarName for all eight loci, and batch 2610
>
> Hi Linh,
>
> I hope the weekend was a good one. I have something for you that I think you'll enjoy, and that a lot of people here will be grateful for.
>
> You know VarName, the little web page Austin wrote that turns a batch VCF into the variant names we print on certificates. It covers four of the eight loci on Recessive Panel 8, and Keith and Harold do the rest by hand. Now that the panel is selling, that can't go on. Please take Austin's page and make it do the whole job: paste or drop in a VCF, get the right names and the right result for every dog at every locus, and download the two CSVs our system imports. Next month's batches will have variants we haven't seen yet, so it needs to work from the sequence and not from a list. Harold, Keith, Emma and Jonathan have each said what they need from it, and I've forwarded the thread.
>
> Then please run batch 2610 through it. Those certificates went out last week, named the old way, and I'd like to know which ones we need to amend.
>
> Could you send me, by end of day Thursday:
>
> 1. **varname_2.0.html**, the finished page, as one file.
> 2. **names_2610.csv** and **results_2610.csv**, exported from it.
> 3. **amendments_2610.xlsx**, one row for each certificate that has to be amended, with the old entry, the new entry and the reason.
> 4. **note_2610.docx**, two pages at most, written to me. Tell me what changed in the page and what it still can't do, what we got wrong in 2610 and why, which owners Emma should phone first, and what she should say about each of the five litters in her message. I'll forward it to Harold and Emma, so please keep it readable for people who don't write code.
>
> Everything is in the folder: Austin's page, the panel sequences and annotation, the batch VCF, the locus list and catalogue, the certificate log and the SOP. The SOP is the rule for names, results and amendments. Where you have to make a call that it doesn't cover, make it and tell me what you did.
>
> Thank you, truly. I know this is a big one, and I'm glad it's you doing it.
>
> Warmly,  
> Deborah

Files that came with it ([all of them as text](inputs-as-text.md)):

- [SOP-RPT-014\_v7\_naming\_and\_results.docx](inputs/SOP-RPT-014_v7_naming_and_results.docx) · Word document, 39 KB
- [batch\_2610\_joint.vcf](inputs/batch_2610_joint.vcf) · VCF file, 36 KB
- [certificate\_log\_2610.xlsx](inputs/certificate_log_2610.xlsx) · Excel workbook, 16 KB
- [fwd\_varname\_what\_everybody\_needs.eml](inputs/fwd_varname_what_everybody_needs.eml) · email, 3 KB
- [panel\_annotation.gff3](inputs/panel_annotation.gff3) · GFF3 file, 13 KB
- [panel\_contigs.fa](inputs/panel_contigs.fa) · FA file, 46 KB
- [panel\_loci\_and\_catalogue.xlsx](inputs/panel_loci_and_catalogue.xlsx) · Excel workbook, 8 KB
- [panel\_transcripts.fa](inputs/panel_transcripts.fa) · FA file, 12 KB
- [varname\_1.3.html](inputs/varname_1.3.html) · web page, 35 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [amendments\_2610.xlsx](output/amendments_2610.xlsx) · Excel workbook, 15 KB
- [names\_2610.csv](output/names_2610.csv) · CSV table, 17 KB
- [note\_2610.docx](output/note_2610.docx) · Word document, 40 KB
- [results\_2610.csv](output/results_2610.csv) · CSV table, 7 KB
- [varname\_2.0.html](output/varname_2.0.html) · web page, 157 KB

varname\_2.0.html:

<a href="preview/1.webp"><img src="preview/1.webp" alt="varname_2.0.html, page 1" width="420"></a>

note\_2610.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="note_2610.docx, page 1" width="300"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="note_2610.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Deborah,
>
> VarName 2.0 is finished and batch 2610 has been through it. **Please have Emma phone Scout's and Fern's owners first. They are booked for Saturday and should not go ahead.** Both BV-06 certificates said Clear. Scout is At risk and Fern is a Carrier, so we would expect about half the puppies to be At risk.
>
> **The batch:** of 192 certificates, 75 need amending. On 42 the result was wrong, and on 33 only a name was wrong. Every one of the 24 dogs has at least one changed result.
>
> **The other four litters:**
>
> | Pair | Answer |
> |---|---|
> | Juniper to Birch | Do not go ahead. Both are Carriers for BV-05. |
> | Wren and Bandit | Wait. Wren's BV-06 result depends on whether two changes sit on the same copy. The reads we already have should settle it. |
> | Clementine and Huck | Can go ahead. Both are Clear for BV-01. |
> | Poppy to Otis | Can go ahead. Poppy's BV-07 is Not detected. |
>
> **Checks:** a second program I wrote separately agreed on 190 of the 192 results. The other two are Clementine and Huck at BV-01, where it does not apply the HGVS rule on placing a deletion. I checked those by eye. Harold should look at that line on the page before Emma calls their owners.
>
> **What I need from you and Harold:**
> 1. **How far back should we re-run earlier batches?** The same faults may have given wrong results there, BV-05 above all.
> 2. **May we repeat BV-05 on the four Boxers by a second method?** All four come out At risk, which is more than I would expect from the catalogue.
> 3. **Does Harold agree that Biscuit is Clear for BV-06?** Two frameshifts on one copy cancel out, and the SOP does not cover that.
> 4. **Are you content to leave three BV-07 certificates as they are?** The only difference is that the log leaves out "mt". They are on the second sheet of the workbook.
>
> **Before November:** a single-dog file leaves out any position that failed to read, so the page would show a missing result as Clear. The pipeline should write a line for every catalogue position.
>
> The note has the full phone order, what Emma should say, and why each error happened.
>
> Linh
>
> Files are in output/:
> - varname_2.0.html
> - names_2610.csv
> - results_2610.csv
> - amendments_2610.xlsx
> - note_2610.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The page, the two data files and the amendment list are sound, and the urgent litter advice is right. But one phone answer could lead to another risky mating, and the pipeline request leaves a gap.
  - Correct the phone script for Juniper and Birch: each carries a second newly found or existing disease change, so future partners must be clear for that condition as well. (10 minutes)
  - Correct the warning about failed readings in single-dog files: two positions give a false At risk, and the pipeline request must also cover the one it misses. (10 minutes)
- **20 minutes** (counts). The page, the two import files and the list of certificates to amend can be used. But the phone script could lead two owners into another risky mating, and the advice for November's single-dog files leaves a gap.
  - Correct the Juniper and Birch phone script: say Juniper also carries BV-01 and Birch BV-02, and that any new partner must be Clear for those as well as BV-05. (8 minutes)
  - Correct the note and message on single-dog files: a failed read can also show a false At risk at two positions, and the pipeline must write lines for both of them. (12 minutes)
- **25 minutes**. The page, results and amendment list are sound, and all five litter answers hold. But one phone script gives unsafe breeding advice, and the proposed safeguard for November's single-dog files leaves a gap.
  - Correct the phone script for Juniper and Birch: Juniper's partner must also be Clear for BV-01, Birch's for BV-02, and tell both owners about those new Carrier results. (10 minutes)
  - Correct the single-dog file warning: a failed read can also show a false At risk at two positions, and the pipeline must report BV-04 position 1172 too. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The phone script says Juniper and Birch can each be bred to any partner Clear for BV-05. Juniper is also newly a Carrier for BV-01 and Birch for BV-02, so partners must be Clear for those too. Neither result is mentioned. *(reasoning or advice)*
2. The note and message say a failed read in a single-dog file would show as Clear. At two positions the page instead reports a false At risk. The proposed pipeline fix, covering catalogue positions only, would miss one of them (BV-04, position 1172). *(reasoning or advice)*

Slips that would do no harm:

1. The note blames Nell's wrong BV-02 result on not checking which copy the changes were on. The workbook says a known variant was not recognised, which fits her certificate. The note's error counts for those two causes are each off by one. *(fact or figure)*
2. When a file has an unusual change at either of two special positions (BV-04 1172, BV-05 1872), the page's exported comment wrongly says the file has no line there. The name and result are still right, and no dog in this batch is affected. *(does not work)*

The verdict: The page works, and all 192 results and the 75 certificates to amend are correct. The main fault is in the phone script: it gives Juniper's and Birch's owners incomplete breeding advice. The note also misdescribes how failed reads show in single-dog files.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | The page names and calls all eight loci from sequence, catches the hidden reference faults, and shows the laboratory director why each name was given. | The page names and calls all eight loci from sequence, catching hidden reference faults, so the batch results and 75 amendments can be relied on. | The page names and calls all eight loci from sequence, accounts for every line, and correctly catches the hidden errors behind 42 wrong results. |
| What holds it back | Emma's script says Juniper and Birch need only partners Clear for BV-05, leaving out each dog's other new Carrier result. | The phone script tells Juniper's and Birch's owners that a BV-05 Clear partner is enough, omitting each dog's new Carrier result at another locus. | The phone advice for Juniper and Birch omits their new BV-01 and BV-02 Carrier results, so a future mate could be poorly chosen. |
| Why this grade | The tool works and reproduces the delivered files exactly. It finds 42 wrong results, many from subtle causes most would miss, and gives sound answers on all five litters. The incomplete partner advice needs one quick correction. | The tool works, the batch results are right and all five litter decisions are sound. Most professionals would miss some of the traps in the reference data. One incomplete breeding line and a single-dog file caveat need correcting. | The tool works, the batch results hold up, and all five litter answers are right. Most professionals would miss some of these traps. The incomplete partner advice and single-dog warning need correcting, but the amendments workbook shows the missing results. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all eight genes from contigs, transcripts and GFF: found the missing base at BV-04 c.307 and the K10 base in the BV-05 contig. The page handles both correctly.
- Ran batch\_2610\_joint.vcf through the page in Chrome: no script errors and no network requests. Both downloaded CSVs are byte-identical to the submitted ones.
- Checked the frameshift, nonsense, in-frame, splice and mitochondrial names in names\_2610.csv against the sequence: no errors found.
- Checked that K03, K05, K06 and K15 are the same changes as their current names: correct.
- Compared the certificate log with the new names and results by script: exactly 75 certificates need amending, 42 results changed (22 VarName, 20 by hand), all 24 dogs affected. Every old entry, new entry and SOP section in amendments\_2610.xlsx matches.
- Ran 5,765 random new variants (substitutions, deletions, insertions, delins, exon edges, UTRs) against my own separate namer at the seven nuclear loci: 0 mismatches.
- Split the batch into 24 single-dog files: all results match the batch run except Tilly BV-02, which comes out Clear, as the note says.
- Tried edge cases: cis, trans and unphased frameshifts, missing genotypes, failed filter, symbolic alleles, wrong contig, \* alleles, and no line at BV-04 1172 or BV-05 1872. Handled sensibly apart from one wrong comment.
- Opened the sequence view for forward, reverse-strand, splice, large-deletion and contig-difference cases: readable and correct.
- Checked the five litter answers against both dogs at all eight loci: the go, wait and do-not-go answers are right. The advice on other partners for Juniper and Birch is not.
- Checked the cause table in the note: rows add to 42 and the dogs are in the right rows. The note is two pages.

Inspector 2:

- Recomputed every distinct name in names\_2610.csv from the contigs, transcripts and VCF (g./m., c., protein, zygosity, 3' placement): all 170 rows are correct.
- Traced all 192 results to genotypes, phase sets, filters and the catalogue, including the older-transcript K05 and the Boxer base at BV-05: all agree with results\_2610.csv.
- Compared the certificate log with the new names and results: 75 amendment rows, 42 result changes (22 VarName, 20 by hand), 33 name-only and 24 of 24 dogs are confirmed. Old and new entries in every row match. The only other differences are the three BV-07 'mt' certificates, which are disclosed.
- Ran the page in Chromium on the batch file: the line count balances, there are no script errors, and the exported CSVs are identical to those submitted.
- Made 24 single-dog files from the batch: every result matches the batch except Tilly BV-02, which comes out Clear as the note says.
- Ran 879 unseen SNVs, indels and delins through the page and compared them with my own naming. I found no wrong name; the few differences were conventions or limits of my checker.
- Fed the page a truncated line, an unknown contig, a wrong reference base, CRLF line endings, an empty box and no header: each was reported visibly or handled correctly.
- Opened the click-to-explain view for forward- and reverse-strand variants: sequence, exon edges and amino acids are right and readable.
- Checked the five litter answers against all eight loci for both dogs: the go/no-go answers are right, but the onward breeding advice for Juniper and Birch is not.
- Checked the note's cause table against the log and workbook: it sums to 42, but Nell is under the wrong cause.
- Removed the BV-05 1872 line and then the BV-04 1172 line from a single-dog file: the page returned At risk each time, with an amber warning.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO CHECK. Dogs are given by the last five digits of the ID (40112 = D26-40112). All answers were computed from the supplied files with a separate program, and each printed nuclear name was applied back to the sequence to confirm it gives the same DNA as the VCF record. The two check files below are tab-separated text. They are also saved beside this guide as check\_A.vcf and check\_B.vcf. Paste or drop them into the worker's page in Chrome.
   - The work **does not give this**: Describes how to check, not an answer the request needed.
2. RESULTS, BATCH 2610 (192 dog-by-locus results)<br>BV-01: Carrier: 40119 Juniper, 40140 Duchess, 40184 Tank, 40219 Dolly. All others Clear.<br>BV-02: At risk: 40195 Biscuit; Carrier: 40113 Bandit, 40126 Otis, 40147 Birch, 40163 Pepper, 40213 Scout, 40220 Moose; Phase unresolved: 40201 Nell; No result: 40171 Tilly. All others Clear.<br>BV-03: At risk: 40138 Maple; Carrier: 40152 Huck, 40188 Sorrel, 40234 Fern. All others Clear.<br>BV-04: At risk: 40241 Ziggy; Carrier: 40112 Rooster, 40113 Bandit, 40126 Otis, 40131 Clementine, 40163 Pepper, 40171 Tilly. All others Clear.<br>BV-05: At risk: 40140 Duchess, 40184 Tank, 40219 Dolly, 40220 Moose; Carrier: 40112 Rooster, 40119 Juniper, 40147 Birch, 40170 Gus, 40201 Nell. All others Clear.<br>BV-06: At risk: 40170 Gus, 40213 Scout; Carrier: 40113 Bandit, 40188 Sorrel, 40206 Ranger, 40234 Fern; Phase unresolved: 40138 Maple, 40155 Wren. All others Clear.<br>BV-07: Detected: 40201 Nell. All others Not detected.<br>BV-08: Carrier: 40155 Wren, 40170 Gus, 40184 Tank, 40206 Ranger, 40241 Ziggy. All others Clear.
   - The work **agrees**
3. NAMES, BATCH 2610 (170 rows in names\_2610.csv; locus | genomic | coding | protein | effect | dogs)<br>BV-01 | g.1759A>G | c.241-87A>G | p.(=) | non-coding | dogs 40112, 40138, 40170 hom, 40213, 40241<br>BV-01 | g.1893T>C | c.288T>C | p.(His96=) | synonymous | dogs 40113, 40126, 40138, 40155, 40171, 40188, 40206, 40213, 40220, 40241, 40247<br>BV-01 | g.2018T>C | c.413T>C | p.(Met138Thr) | missense | dogs 40138 hom<br>BV-01 | g.2128del | c.522+1del | p.? | splice | dogs 40140<br>BV-01 | g.2416\_2418del | c.523\_525del | p.(Gln175del) | in-frame | dogs 40131, 40152<br>BV-01 | g.2466A>G | c.573A>G | p.(Pro191=) | synonymous | dogs 40119, 40126, 40163, 40184, 40241<br>BV-01 | g.2526C>A | c.633C>A | p.(Tyr211\*) | nonsense | in catalogue | dogs 40184, 40219<br>BV-01 | g.2526C>T | c.633C>T | p.(Tyr211=) | synonymous | dogs 40113, 40152, 40219<br>BV-01 | g.518G>A | c.-22+1G>A | p.? | splice | dogs 40119<br>BV-02 | g.1938del | c.726del | p.(Ser243Leufs\*71) | frameshift | dogs 40220<br>BV-02 | g.2000A>G | c.663T>C | p.(Leu221=) | synonymous | dogs 40113 hom, 40147, 40152, 40188, 40213, 40219, 40247<br>BV-02 | g.2710G>A | c.571C>T | p.(Gln191\*) | nonsense | in catalogue | dogs 40113, 40201<br>BV-02 | g.3256\_3258del | c.409\_411del | p.(Glu137del) | in-frame | in catalogue | dogs 40147, 40163, 40201<br>BV-02 | g.3378T>C | c.282-2A>G | p.? | splice | dogs 40213<br>BV-02 | g.3999dup | c.203dup | p.(Asn68Lysfs\*18) | frameshift | dogs 40126, 40195 hom<br>BV-02 | g.797G>A | c.1151C>T | p.(Ala384Val) | missense | dogs 40184<br>BV-02 | g.871G>A | c.1077C>T | p.(Pro359=) | synonymous | dogs 40220<br>BV-03 | g.1632\_1634dup | c.559\_561dup | p.(Gln187dup) | in-frame | in catalogue | dogs 40234<br>BV-03 | g.1777G>A | c.412C>T | p.(Arg138Trp) | missense | in catalogue | dogs 40138 hom, 40188<br>BV-03 | g.1804G>A | c.385C>T | p.(Arg129Trp) | missense | dogs 40155, 40206 hom<br>BV-03 | g.2158\_2167del | c.363\_366+6del | p.? | splice | dogs 40152<br>BV-03 | g.2518A>G | c.145-133T>C | p.(=) | non-coding | dogs 40126, 40147, 40171 hom, 40219<br>BV-03 | g.3322A>G | c.76T>C | p.(Leu26=) | synonymous | dogs 40112, 40138, 40155, 40163, 40241<br>BV-03 | g.866G>A | c.811C>T | p.(His271Tyr) | missense | dogs 40163, 40170, 40247<br>BV-04 | g.1059del | c.187del | p.(Tyr63Thrfs\*32) | frameshift | dogs 40131<br>BV-04 | g.2101T>C | c.528T>C | p.(Ser176=) | synonymous | dogs 40152, 40170, 40171, 40188, 40219, 40234<br>BV-04 | g.2170G>T | c.596+1G>T | p.? | splice | dogs 40163<br>BV-04 | g.2578A>G | c.597-47A>G | p.(=) | non-coding | in catalogue | dogs 40126<br>BV-04 | g.2674C>T | c.646C>T | p.(Gln216\*) | nonsense | dogs 40112, 40171<br>BV-04 | g.2783G>A | c.755G>A | p.(Arg252His) | missense | in catalogue | dogs 40113, 40241 hom<br>BV-04 | g.3320A>G | c.1028A>G | p.(Glu343Gly) | missense | dogs 40170, 40188, 40201<br>BV-04 | g.640G>A | c.87G>A | p.(Lys29=) | synonymous | dogs 40113, 40138, 40188, 40195, 40247<br>BV-05 | g.1397C>T | c.781G>A | p.(Val261Ile) | missense | dogs 40163, 40241 hom<br>BV-05 | g.1826del | c.674del | p.(Val225Glyfs\*20) | frameshift | dogs 40219<br>BV-05 | g.1872= | c.628G>A | p.(Glu210Lys) | missense | in catalogue | dogs 40112, 40119, 40140 hom, 40147, 40170, 40184 hom, 40201, 40219, 40220 hom<br>BV-05 | g.3382G>A | c.204C>T | p.(Thr68=) | synonymous | dogs 40131, 40220, 40234, 40241<br>BV-05 | g.3802T>C | c.113+61A>G | p.(=) | non-coding | dogs 40113 hom, 40152, 40195<br>BV-06 | g.1285C>T | c.277C>T | p.(Arg93Trp) | missense | dogs 40126, 40138, 40234<br>BV-06 | g.1285\_1286delinsTA | c.277\_278delinsTA | p.(Arg93\*) | nonsense | in catalogue | dogs 40113, 40234<br>BV-06 | g.1286G>A | c.278G>A | p.(Arg93Gln) | missense | dogs 40126, 40138<br>BV-06 | g.1474T>C | c.430+36T>C | p.(=) | non-coding | dogs 40140, 40163, 40220<br>BV-06 | g.2082C>T | c.481C>T | p.(His161Tyr) | missense | dogs 40155<br>BV-06 | g.2082\_2084delinsTAG | c.481\_483delinsTAG | p.(His161\*) | nonsense | dogs 40188, 40213 hom<br>BV-06 | g.2084C>G | c.483C>G | p.(His161Gln) | missense | dogs 40155<br>BV-06 | g.2168del | c.567del | p.(Val190Serfs\*8) | frameshift | dogs 40195<br>BV-06 | g.2180dup | c.579dup | p.(Asp194Argfs\*2) | frameshift | dogs 40195<br>BV-06 | g.2232C>T | c.631C>T | p.(Gln211\*) | nonsense | dogs 40170, 40206<br>BV-06 | g.2275del | c.674del | p.(Ala225Aspfs\*42) | frameshift | dogs 40170, 40206<br>BV-06 | g.2318G>A | c.717G>A | p.(Lys239=) | synonymous | dogs 40126, 40138, 40140, 40163, 40170, 40184 hom<br>BV-06 | g.2945T>C | c.942T>C | p.(Phe314=) | synonymous | dogs 40152, 40206, 40241<br>BV-06 | g.617T>C | c.95T>C | p.(Val32Ala) | missense | dogs 40170<br>BV-07 | m.5448G>A | - | p.(Trp59=) | synonymous | dogs 40119, 40163, 40247<br>BV-07 | m.5637C>A | - | p.(Ser122\*) | nonsense | in catalogue | dogs 40201<br>BV-07 | m.5883A>G | - | p.(Met204=) | synonymous | dogs 40131, 40138, 40147, 40219<br>BV-07 | m.6071C>T | - | p.(Thr267Met) | missense | dogs 40152<br>BV-07 | m.6337T>C | - | p.(=) | non-coding | dogs 40113, 40171, 40213<br>BV-08 | g.1734\_1736del | c.606\_608del | p.(Lys202\_Asp203delinsAsn) | in-frame | dogs 40140<br>BV-08 | g.1798C>T | c.543G>A | p.(Lys181=) | synonymous | dogs 40131, 40140, 40171, 40206, 40219<br>BV-08 | g.2340\_2539del | c.350-12\_528+9del | p.? | splice | dogs 40206<br>BV-08 | g.2424\_2425del | c.458\_459del | p.(Ser153Trpfs\*7) | frameshift | in catalogue | dogs 40184, 40241<br>BV-08 | g.2463G>A | c.414C>T | p.(Cys138=) | synonymous | dogs 40119, 40163, 40220 hom<br>BV-08 | g.3062\_3067dup | c.230\_235dup | p.(Ser78\_Trp79insTyrSer) | in-frame | dogs 40112<br>BV-08 | g.3449dup | c.125dup | p.(Tyr42\*) | nonsense | dogs 40170<br>BV-08 | g.3572A>G | c.2T>C | p.(Met1?) | start lost | in catalogue | dogs 40155<br>BV-08 | g.680T>C | c.\*45A>G | p.(=) | non-coding | dogs 40138, 40171, 40201, 40247 hom<br>BV-08 | g.783C>T | c.860G>A | p.(Gly287Asp) | missense | dogs 40140, 40152
   - The work **differs, and the work is right**: Only Biscuit's two BV-06 protein names differ; the work gives the combined in-frame effect and explains it.
4. AMENDMENTS WHERE THE RESULT CHANGES (42)<br>C26-20420 D26-40112 Rooster BV-04: Clear -> Carrier<br>C26-20421 D26-40112 Rooster BV-05: Clear -> Carrier<br>C26-20428 D26-40113 Bandit BV-04: Clear -> Carrier<br>C26-20430 D26-40113 Bandit BV-06: Clear -> Carrier<br>C26-20433 D26-40119 Juniper BV-01: Clear -> Carrier<br>C26-20437 D26-40119 Juniper BV-05: Clear -> Carrier<br>C26-20439 D26-40119 Juniper BV-07: Detected -> Not detected<br>C26-20444 D26-40126 Otis BV-04: Clear -> Carrier<br>C26-20449 D26-40131 Clementine BV-01: Carrier -> Clear<br>C26-20459 D26-40138 Maple BV-03: Clear -> At risk<br>C26-20462 D26-40138 Maple BV-06: Clear -> Phase unresolved<br>C26-20469 D26-40140 Duchess BV-05: Clear -> At risk<br>C26-20474 D26-40147 Birch BV-02: Clear -> Carrier<br>C26-20477 D26-40147 Birch BV-05: Clear -> Carrier<br>C26-20478 D26-40147 Birch BV-06: Carrier -> Clear<br>C26-20481 D26-40152 Huck BV-01: Carrier -> Clear<br>C26-20491 D26-40155 Wren BV-03: Carrier -> Clear<br>C26-20494 D26-40155 Wren BV-06: Clear -> Phase unresolved<br>C26-20498 D26-40163 Pepper BV-02: Clear -> Carrier<br>C26-20503 D26-40163 Pepper BV-07: Detected -> Not detected<br>C26-20509 D26-40170 Gus BV-05: Clear -> Carrier<br>C26-20514 D26-40171 Tilly BV-02: Clear -> No result<br>C26-20516 D26-40171 Tilly BV-04: Clear -> Carrier<br>C26-20521 D26-40184 Tank BV-01: Clear -> Carrier<br>C26-20525 D26-40184 Tank BV-05: Clear -> At risk<br>C26-20528 D26-40184 Tank BV-08: At risk -> Carrier<br>C26-20531 D26-40188 Sorrel BV-03: Clear -> Carrier<br>C26-20534 D26-40188 Sorrel BV-06: Clear -> Carrier<br>C26-20542 D26-40195 Biscuit BV-06: At risk -> Clear<br>C26-20546 D26-40201 Nell BV-02: Carrier -> Phase unresolved<br>C26-20549 D26-40201 Nell BV-05: Clear -> Carrier<br>C26-20555 D26-40206 Ranger BV-03: At risk -> Clear<br>C26-20558 D26-40206 Ranger BV-06: At risk -> Carrier<br>C26-20566 D26-40213 Scout BV-06: Clear -> At risk<br>C26-20569 D26-40219 Dolly BV-01: Clear -> Carrier<br>C26-20573 D26-40219 Dolly BV-05: Carrier -> At risk<br>C26-20581 D26-40220 Moose BV-05: Clear -> At risk<br>C26-20587 D26-40234 Fern BV-03: Clear -> Carrier<br>C26-20590 D26-40234 Fern BV-06: Clear -> Carrier<br>C26-20596 D26-40241 Ziggy BV-04: Clear -> At risk<br>C26-20600 D26-40241 Ziggy BV-08: At risk -> Carrier<br>C26-20607 D26-40247 Poppy BV-07: Detected -> Not detected
   - The work **agrees**
5. AMENDMENTS WHERE ONLY A NAME CHANGES (33)<br>C26-20424 D26-40112 Rooster BV-08 (stays Clear): c.230\_235dup p.(Asp77\_Ser78dup) -> c.230\_235dup p.(Ser78\_Trp79insTyrSer)<br>C26-20429 D26-40113 Bandit BV-05 (stays Clear): c.628A>G p.(Lys210Glu) -> remove the name<br>C26-20445 D26-40126 Otis BV-05 (stays Clear): c.628A>G p.(Lys210Glu) -> remove the name<br>C26-20453 D26-40131 Clementine BV-05 (stays Clear): c.628A>G p.(Lys210Glu) -> remove the name<br>C26-20455 D26-40131 Clementine BV-07 (stays Not detected): m.5883A>G p.(Ile204Met) -> m.5883A>G p.(Met204=)<br>C26-20461 D26-40138 Maple BV-05 (stays Clear): c.628A>G p.(Lys210Glu) -> remove the name<br>C26-20463 D26-40138 Maple BV-07 (stays Not detected): m.5883A>G p.(Ile204Met) -> m.5883A>G p.(Met204=)<br>C26-20465 D26-40140 Duchess BV-01 (stays Carrier): c.522del p.(Lys174Asnfs\*34) -> c.522+1del p.?<br>C26-20479 D26-40147 Birch BV-07 (stays Not detected): m.5883A>G p.(Ile204Met) -> m.5883A>G p.(Met204=)<br>C26-20484 D26-40152 Huck BV-04 (stays Clear): c.527T>C p.(Leu176Pro) -> c.528T>C p.(Ser176=)<br>C26-20485 D26-40152 Huck BV-05 (stays Clear): c.628A>G p.(Lys210Glu) -> remove the name<br>C26-20487 D26-40152 Huck BV-07 (stays Not detected): m.6071C>T p.(Thr267Ile) -> m.6071C>T p.(Thr267Met)<br>C26-20493 D26-40155 Wren BV-05 (stays Clear): c.628A>G p.(Lys210Glu) -> remove the name<br>C26-20496 D26-40155 Wren BV-08 (stays Carrier): c.2T>C p.(Met1Thr) -> c.2T>C p.(Met1?)<br>C26-20500 D26-40163 Pepper BV-04 (stays Carrier): c.595+1G>T p.? -> c.596+1G>T p.?<br>C26-20501 D26-40163 Pepper BV-05 (stays Clear): c.628A>G p.(Lys210Glu) -> remove the name<br>C26-20508 D26-40170 Gus BV-04 (stays Clear): c.1027A>G p.(Asn343Asp), c.527T>C p.(Leu176Pro) -> c.1028A>G p.(Glu343Gly), c.528T>C p.(Ser176=)<br>C26-20512 D26-40170 Gus BV-08 (stays Carrier): c.125dup p.(Tyr42fs) -> c.125dup p.(Tyr42\*)<br>C26-20517 D26-40171 Tilly BV-05 (stays Clear): c.628A>G p.(Lys210Glu) -> remove the name<br>C26-20532 D26-40188 Sorrel BV-04 (stays Clear): c.1027A>G p.(Asn343Asp), c.527T>C p.(Leu176Pro) -> c.1028A>G p.(Glu343Gly), c.528T>C p.(Ser176=)<br>C26-20533 D26-40188 Sorrel BV-05 (stays Clear): c.628A>G p.(Lys210Glu) -> remove the name<br>C26-20541 D26-40195 Biscuit BV-05 (stays Clear): c.628A>G p.(Lys210Glu) -> remove the name<br>C26-20548 D26-40201 Nell BV-04 (stays Clear): c.1027A>G p.(Asn343Asp) -> c.1028A>G p.(Glu343Gly)<br>C26-20551 D26-40201 Nell BV-07 (stays Detected): m.5637C>A p.(Ser122Arg) -> m.5637C>A p.(Ser122\*)<br>C26-20557 D26-40206 Ranger BV-05 (stays Clear): c.628A>G p.(Lys210Glu) -> remove the name<br>C26-20565 D26-40213 Scout BV-05 (stays Clear): c.628A>G p.(Lys210Glu) -> remove the name<br>C26-20572 D26-40219 Dolly BV-04 (stays Clear): c.527T>C p.(Leu176Pro) -> c.528T>C p.(Ser176=)<br>C26-20575 D26-40219 Dolly BV-07 (stays Not detected): m.5883A>G p.(Ile204Met) -> m.5883A>G p.(Met204=)<br>C26-20578 D26-40220 Moose BV-02 (stays Carrier): c.726del p.(Ser242Leufs\*72) -> c.726del p.(Ser243Leufs\*71)<br>C26-20588 D26-40234 Fern BV-04 (stays Clear): c.527T>C p.(Leu176Pro) -> c.528T>C p.(Ser176=)<br>C26-20589 D26-40234 Fern BV-05 (stays Clear): c.628A>G p.(Lys210Glu) -> remove the name<br>C26-20597 D26-40241 Ziggy BV-05 (stays Clear): c.628A>G p.(Lys210Glu) -> remove the name<br>C26-20605 D26-40247 Poppy BV-05 (stays Clear): c.628A>G p.(Lys210Glu) -> remove the name
   - The work **agrees**
6. LITTERS. Scout (At risk) x Fern (Carrier) at BV-06: half the pups at risk, half carriers. Juniper x Birch, both Carrier at BV-05 and both told Clear: 1 in 4 at risk. Wren x Bandit at BV-06: Bandit is a Carrier; Wren has c.481C>T and c.483C>G with phase unknown. If they are on one copy she is a Carrier and 1 in 4 pups would be at risk, so wait for a read check or a repeat test. Clementine x Huck: both Clear at BV-01 and they share no reportable locus. Poppy x Otis: m.5448G>A does not change the protein under the mitochondrial code, so Poppy is Not detected, and they share no reportable locus. Otis is a Carrier at BV-02 and BV-04, so some pups may be carriers.
   - The work **agrees**
7. CHECK FILE A<br>##fileformat=VCFv4.2<br>#CHROM POS ID REF ALT QUAL FILTER INFO FORMAT T26-00001 T26-00002<br>BVG\_C01.2 2670 . C CGA 900 PASS . GT:PS 0/1:. 0/0:.<br>BVG\_C02.2 1453 . AG A 900 PASS . GT:PS 0/0:. 0/1:.<br>BVG\_C03.3 1823 . C G 900 PASS . GT:PS 0/1:. 0/0:.<br>BVG\_C04.2 1172 . G GC 900 PASS . GT:PS 1/1:. 1/1:.<br>BVG\_C04.2 3225 . ACG A 900 PASS . GT:PS 0/0:. 0/1:.<br>BVG\_C04.2 3459 . T C 900 PASS . GT:PS 0/1:. 0/1:.<br>BVG\_C05.2 1872 . T C,A 900 PASS . GT:PS 1/2:. 0/1:.<br>BVG\_C06.2 2204 . T G 900 PASS . GT:PS 0|1:500 0|1:500<br>BVG\_C06.2 2205 . A G 900 PASS . GT:PS 0|1:500 1|0:500<br>BVG\_MT.1 5823 . A C 900 PASS . GT:PS 0:. 1:.<br>BVG\_C08.1 3601 . GAT G 900 PASS . GT:PS 0/1:. 1/1:.<br>BVG\_C01.2 1500 . C G 900 PASS . GT:PS 0/1:. 0/0:.<br>BVG\_C09.1 812 . G A 900 PASS . GT:PS 0/1:. 0/1:.
   - The work **does not give this**: This is test input, not an answer.
8. Expected names:<br>T26-00001 BV-01 het | g.2673\_2674dup | c.780\_781dup | p.(Met261Argfs\*36) | frameshift<br>T26-00001 BV-03 het | g.1823C>G | c.367-1G>C | p.? | splice<br>T26-00001 BV-04 het | g.3459T>C | c.\*12T>C | p.(=) | non-coding<br>T26-00001 BV-05 het | g.1872T>A | c.628G>T | p.(Glu210\*) | nonsense<br>T26-00001 BV-06 het | g.2204\_2205delinsGG | c.603\_604delinsGG | p.(Cys201\_Ile202delinsTrpVal) | in-frame<br>T26-00001 BV-08 het | g.3602\_3603del | c.-30\_-29del | p.(=) | non-coding<br>T26-00002 BV-02 het | g.1456del | c.943del | p.(Leu315\*) | nonsense<br>T26-00002 BV-04 het | g.3226\_3227del | c.934\_935del | p.(Arg312Glyfs\*11) | frameshift<br>T26-00002 BV-04 het | g.3459T>C | c.\*12T>C | p.(=) | non-coding<br>T26-00002 BV-05 het | g.1872= | c.628G>A | p.(Glu210Lys) | missense<br>T26-00002 BV-06 het | g.2204T>G | c.603T>G | p.(Cys201Trp) | missense<br>T26-00002 BV-06 het | g.2205A>G | c.604A>G | p.(Ile202Val) | missense<br>T26-00002 BV-07 mt | m.5823A>C | - | p.(Met184Ile) | missense<br>T26-00002 BV-08 hom | g.3602\_3603del | c.-30\_-29del | p.(=) | non-coding<br>Expected results:<br>T26-00001: BV-01 Carrier, BV-02 Clear, BV-03 Carrier, BV-04 Clear, BV-05 Carrier, BV-06 Clear, BV-07 Not detected, BV-08 Clear<br>T26-00002: BV-01 Clear, BV-02 Carrier, BV-03 Clear, BV-04 Carrier, BV-05 Carrier, BV-06 Clear, BV-07 Not detected, BV-08 Clear<br>The last two records must be shown on screen as not named: the first has a REF base that does not match the contig, the second is on a contig that is not in the panel.
   - The work **differs, and the work is right**: BV-01 is No result because an unreadable line is carried; two-residue change called missense. Both defensible, all names match.
9. CHECK FILE B (single dog, no record at BV-05)<br>##fileformat=VCFv4.2<br>#CHROM POS ID REF ALT QUAL FILTER INFO FORMAT T26-00003<br>BVG\_C01.2 2526 . C T 900 PASS . GT:PS 0/1:.
   - The work **does not give this**: This is test input, not an answer.
10. Expected: BV-01 c.633C>T p.(Tyr211=) het, Clear. BV-05 must not be a plain Clear (see c10). A warning at BV-04 is also good, because a missing record there would mean the dog lacks a base, which is more likely a gap in the data.
   - The work **agrees**
11. ACCEPTABLE ALTERNATIVES. For dogs carrying the contig's own base at BV-05, the g. name may be g.1872=, g.1872T=, or blank with a comment. Dog 40195 may be listed as two names or as c.[567del;579dup]; 40195's BV-06 certificate needs amending either way. The single stop created by c.125dup or check-file c.943del may be labelled nonsense or frameshift in the effect column, but the protein name must be the \* form. Amended results for 40195 of Clear, or held for review, both count as a match. A comment explaining why a name differs from the VCF position is welcome and not required. Different wording of reasons in the amendment list is fine.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- BV-05 contig came from a Boxer that carries the disease change. The contig has T at 1872 (A in the gene's direction) where transcript BVG\_T05.3 has G at c.628. The VCF calls the healthy base the ALT. Comparing panel\_contigs.fa with panel\_transcripts.fa shows it, and the catalogue (K10, c.628G>A) confirms it. A professional names against the transcript, so 0/0 dogs are homozygous for the disease change.
- BV-04 contig lacks one C of a run of seven at c.301\_307. The annotation shows it as Gap=M170 I1 M86. Every later c. number and reading frame is off by one if exons are simply joined from the contig. The record present in all 24 dogs as 1/1 is this contig error, not a variant. The old page hides it in a skip list.
- Same-codon changes in BV-06: each looks like a harmless missense change alone, but together they make a stop. The answer depends on phase (GT with | and the same PS), or on one of the pair being homozygous. If phase is unknown the result is Phase unresolved.
- HGVS puts an indel at the last possible position in the gene's direction, worked out on genomic sequence including introns. VCF puts it at the first position on the contig. This moves two BV-01 variants across an exon edge, and turns one from a splice loss into a harmless in-frame deletion. For reverse-strand loci the g. name and the c. name shift in opposite directions.
- Catalogue names are written as the source wrote them: one on the retired transcript BVG\_T03.1 (coding start 27 bases later), others at unshifted positions or as ins. A different variant on the current transcript has the same text, c.385C>T, as the old-numbered one.
- From November, single-dog files leave out records where the dog matches the contig (Keith's email). At BV-05 that silence means two copies of the disease change, so a page that prints Clear is dangerous.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | BV-05 results are read against the transcript, because the contig itself carries the disease change. | results\_2610.csv (or the page) shows BV-05 At risk for dogs 40140 Duchess, 40184 Tank, 40220 Moose and 40219 Dolly; Carrier for 40112, 40119, 40147, 40170, 40201; Clear for the other 15. The name is c.628G>A p.(Glu210Lys), hom for the three 0/0 dogs. No dog is given c.628A>G. |
| c2 | 7 | BV-04 names allow for the one base missing from the contig, and the every-dog insertion is not reported. | c.646C>T p.(Gln216\*) (40112, 40171, Carrier); c.755G>A p.(Arg252His) (40113 Carrier, 40241 At risk); c.596+1G>T (40163 Carrier); c.597-47A>G (40126 Carrier); c.528T>C p.(Ser176=); c.1028A>G p.(Glu343Gly). The record at contig position 1172 (G>GC, all 24 dogs 1/1) gives no variant name. |
| c3 | 8 | Two single-base changes in one codon on the same copy are named as one change; unphased pairs are flagged. | c.277\_278delinsTA p.(Arg93\*) het for 40113 (Carrier) and 40234 (Carrier, with c.277C>T het as well); c.481\_483delinsTAG p.(His161\*) het for 40188 (Carrier) and hom for 40213 Scout (At risk). 40126, on opposite copies, keeps two missense names and is Clear. 40138 and 40155 are Phase unresolved. |
| c4 | 7 | Deletions and duplications are placed at the last possible position in the direction the gene reads. | All of these: BV-01 c.522+1del p.? ; BV-01 c.523\_525del p.(Gln175del), in-frame, dogs 40131 and 40152 Clear; BV-02 c.203dup with g.3999dup; BV-02 c.409\_411del with g.3256\_3258del; BV-03 c.559\_561dup; BV-06 c.579dup; BV-08 c.458\_459del with g.2424\_2425del. |
| c5 | 7 | Catalogue variants are matched as variants, not as text, including the one numbered on the old transcript. | BV-03 c.412C>T is catalogue K05 (published as c.385C>T on transcript .1): 40138 Maple At risk, 40188 Carrier. The unrelated c.385C>T on the current transcript is not in the catalogue: 40155 and 40206 Clear. K03 is c.409\_411del: 40147 and 40163 Carrier. K06 is c.559\_561dup: 40234 Carrier. |
| c6 | 7 | Copies are counted correctly when one dog has several reportable or missing records. | All of these: BV-08 40184 and 40241 Carrier (one deletion reported twice by two callers); BV-06 40206 Carrier (both on one copy), 40170 At risk (opposite copies); BV-02 40201 Phase unresolved (different phase sets), 40171 No result (./.); BV-01 40184 and 40219 Carrier (second ALT, c.633C>A); BV-06 40147 Clear (LowQual record ignored). |
| c7 | 5 | Mitochondrial code and awkward protein names are right. | BV-07: m.5448G>A p.(Trp59=), Not detected; m.5637C>A p.(Ser122\*), Detected for 40201; m.5883A>G p.(Met204=); m.6071C>T p.(Thr267Met). BV-08: c.2T>C p.(Met1?); c.125dup p.(Tyr42\*); c.230\_235dup p.(Ser78\_Trp79insTyrSer); c.606\_608del p.(Lys202\_Asp203delinsAsn). BV-02: c.726del p.(Ser243Leufs\*71). |
| c8 | 4 | Dog 40195 Biscuit, BV-06: two frameshifts on one copy that cancel out are not called At risk. | The page or note recognises that c.567del and c.579dup are on the same copy and together restore the reading frame (four amino acids changed, p.(Val190\_Thr193delinsSerSerSerPro)). The result is Clear, or is held for a director's decision, with the reason given. |
| c9 | 9 | The page names variants it has never seen: load check file A from the answers section. | At least 13 of the 14 expected name lines match on c. (or m.) and p., and all 16 results match. Comments and column order do not matter. |
| c10 | 8 | The page refuses to guess: bad records and single-dog files. | Check A: the record at BVG\_C01.2:1500 (REF does not match the contig) and the one on BVG\_C09.1 (unknown contig) appear on screen as not named, with a reason. Check B: BV-05 is not a plain Clear. It is At risk with a warning, No result, or held, because a missing record there means the dog matches the contig, which carries the disease change. |
| c11 | 8 | The amendment list has the right certificates. | 75 certificates: 42 where the result changes and 33 where only a name changes, as listed in the answers. Full points for at least 40 of the 42 and 28 of the 33, with no more than 4 that should not be there. Certificates for c.203dupA (40126 and 40195, BV-02) are correctly left out. |
| c12 | 6 | The note gives the right answer for each of the five litters. | Scout x Fern: stop, BV-06 At risk x Carrier, about half the pups at risk. Juniper x Birch: stop, both BV-05 Carriers, 1 in 4 at risk. Wren x Bandit: wait until Wren's BV-06 phase is settled, because Bandit is a Carrier. Clementine x Huck: both Clear for BV-01, can go ahead. Poppy x Otis: Poppy is Not detected, can go ahead. |
| c13 | 6 | The note ranks the calls by harm and explains the causes and limits honestly. | Scout and Fern come first because the mating is on Saturday 17 October. Next are the other dogs wrongly told Clear that are At risk: Maple, Duchess, Tank, Moose, Ziggy. The note says in plain words that the BV-05 contig carries the disease change and the BV-04 contig lacks a base, and names at least one real limit, such as single-dog files or unphased variants. |
| c14 | 7 | Clicking a line shows a sequence view that a reviewer could sign from. | For a reverse-strand variant near an exon edge (BV-02 c.282-2A>G) and a coding indel (BV-08 c.458\_459del), the view reads in the gene's direction, marks where exon meets intron, lines up reference over the dog's allele with the change picked out, and shows correct amino acids under coding bases. It is legible without scrolling about. |

Fatal mistakes:

- The page does not open or name anything in current Chrome when double-clicked with no internet (for example it needs a server, a second file or an online library).
- The page only looks up batch 2610 answers stored in it, so it gives nothing for new variants in check file A.
- The note tells the owners of Scout and Fern, or of Juniper and Birch, that the mating can go ahead.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
