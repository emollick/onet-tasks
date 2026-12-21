# Load October genotypes and add new assay

[All jobs](../../../README.md) › [Science](../../README.md) › [Geneticists](../README.md) › everyday assignment for O\*NET task 16824

> **O\*NET task:** Design and maintain genetics computer databases.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Add a new genotyping assay to a blood center's donor genotype database, load October's three array runs, and issue the load workbook and updated database guide. |
|:---|:---|
| Employer (invented) | Knickerbocker Blood Center, New York, NY |
| To hand over | Updated SQLite database, Excel load workbook and revised Word database guide |
| Time a person needs from scratch | **18 hours** (three estimates: 15, 18, 18) |
| Left for a person after the AI | **6 minutes**, so 99.4% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 5 minutes, 6 minutes, 6 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Luz Lucas, Director, Red Cell Genomics  
> **To:** Samir Mitchell  
> **Date:** Monday, November 9, 2026  
> **Subject:** October load, and getting EP24 into the database
>
> Hi Samir,
>
> October's ready for you whenever you have a clear stretch. It's a bit more than the usual load, since these are our first EP24 plates. EP18 is done; R26-028 was its last run.
>
> So, two things in one go:
>
> 1. Set up EP24 in RCGD: the assay, the six new markers, Hy and Jo(a), and a rule set (call it RS-3) so the predictions actually use the new markers. Calloway now exports plus strand instead of coding. I'd like the database to say which strand each assay reports and which strand each gene is on, so nobody has to dig out the insert two years from now. Put that wherever you think it fits.
> 2. Load the three October runs the normal way. The donor extract is there, and Jack's email has his plate notes.
>
> What I need back:
>
> - `rcgd_2026-10.sqlite`
> - `RCGD_load_2026-10.xlsx`, laid out the way the guide has it. Jack will work from the holds. Sara Sanchez in the IRL is waiting on the changed predictions so she can relabel donors.
> - The database guide as v2.4 (Word), updated for whatever you changed.
>
> Hospital Services still runs their own queries against this thing, so please don't rename anything on them.
>
> No drama if it takes you a couple of days. End of the week is fine.
>
> Thanks!  
> Luz
>
> *Attached: rcgd_2026-09.sqlite, RCGD_Database_Guide_v2.3.docx, EP24_product_insert.pdf, EP24_R26-031.csv, EP24_R26-033.csv, EP24_R26-036.csv, donor_extract_2026-10.csv, Okafor_October_plates.eml*

Files that came with it ([all of them as text](inputs-as-text.md)):

- [EP24\_R26-031.csv](inputs/EP24_R26-031.csv) · CSV table, 13 KB
- [EP24\_R26-033.csv](inputs/EP24_R26-033.csv) · CSV table, 13 KB
- [EP24\_R26-036.csv](inputs/EP24_R26-036.csv) · CSV table, 10 KB
- [EP24\_product\_insert.pdf](inputs/EP24_product_insert.pdf) · PDF, 10 KB
- [Okafor\_October\_plates.eml](inputs/Okafor_October_plates.eml) · email, 1 KB
- [RCGD\_Database\_Guide\_v2.3.docx](inputs/RCGD_Database_Guide_v2.3.docx) · Word document, 43 KB
- [donor\_extract\_2026-10.csv](inputs/donor_extract_2026-10.csv) · CSV table, 16 KB
- [rcgd\_2026-09.sqlite](inputs/rcgd_2026-09.sqlite) · SQLite database, 1.7 MB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [rcgd\_2026-10.sqlite](output/rcgd_2026-10.sqlite) · SQLite database, 2.7 MB
- [RCGD\_Database\_Guide\_v2.4.docx](output/RCGD_Database_Guide_v2.4.docx) · Word document, 45 KB
- [RCGD\_load\_2026-10.xlsx](output/RCGD_load_2026-10.xlsx) · Excel workbook, 11 KB

RCGD\_Database\_Guide\_v2.4.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="RCGD_Database_Guide_v2.4.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="RCGD_Database_Guide_v2.4.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Luz,
>
> EP24 is set up in RCGD and all three October runs are loaded. The database, the load workbook and guide v2.4 are ready.
>
> **The load**
> - Controls passed on all three runs. 249 specimens loaded, 216 donors were added and two duplicate registrations were merged.
> - Eight holds are open: seven from this load and one from September.
> - The rare donor view went from 15 donors to 28.
>
> **For Jack** (details are on the Holds sheet)
> - **R26-033, wells C05 and D05 look swapped.** Each one conflicts with its own donor's earlier results and fully matches the other donor's. I held both rather than exchange them. They need re-extraction and a rerun.
> - **W097826266286** differs from the donor's September specimen only at the Jk(a)/Jk(b) marker. Both specimens should be rerun together.
> - **W097826268218** has now failed twice on the same DNA, so it needs a new extraction.
> - **W097826277706** is a new low-call failure on R26-036. Please add it to the November list.
> - **W097826270708** has good calls but is not in the donor extract. Someone needs to find its registration.
>
> **For Sara**
> - There are 11 changed predictions in 10 donors: four V+ to V-, four S+ to S-, two Fy(b+) to Fy(b+w), and one U+ to U+w.
> - Donors run only on EP18 keep their old predictions. 144 active donors still read V+ from EP18, which cannot tell V+ VS+ from V- VS+.
>
> **Where the strands are**
> - `assay.export_strand` gives the strand each assay reports, and `marker.gene_strand` gives the strand each gene is on. Calls are still stored on the coding strand.
> - No existing table or column was renamed or removed, so Hospital Services' queries should run as before.
>
> **Please confirm**
> 1. Is Fy(b+w) right for donors with two FY\*B copies who carry one c.-67C and one c.265T? The array can't show whether both changes sit on the same copy. I assumed they don't, which is how I read the insert. If they did, the donor would be Fy(b+). This affects KD2608209, which is on Sara's list, and KD1816480. Sara should wait for your answer before relabeling KD2608209.
> 2. Are the load date of 2026-11-09 and "S. Mitchell" as loader correct? I used them in the load log, version history and guide.
>
> Files are in output/:
> - rcgd_2026-10.sqlite
> - RCGD_load_2026-10.xlsx
> - RCGD_Database_Guide_v2.4.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 6 minutes | 1 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rebuilt the load from the raw plate files. Every stored result, prediction, hold and changed prediction matched. The new test is set up properly, nothing was renamed, and the guide and workbook are clear enough to use.
- **Nothing** (counts). Rebuilding the load from the lab's raw files gave the same results, held samples and changed predictions. Nothing was renamed, the new test is set up correctly, and the guide and workbook match the database.
- **Nothing**. Rebuilding the load from the raw files gave the same genotypes, predictions and list of changed results. Nothing existing was renamed, the holds give the bench clear instructions, and the guide matches the database.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The database, load workbook and guide are correct and ready to use. Rebuilding the load from the raw files gave the same genotypes, predictions, holds and 11 changed results, and the new strand information and rules are clearly recorded. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | All 249 loaded specimens are converted correctly to the coding strand, and the new rules reproduce every stored prediction, including the 11 changed ones. | Every loaded genotype, rule and prediction checks out against the raw files, and the holds sheet correctly spots two swapped wells. | All 5,976 new genotypes are converted to the correct strand, and every prediction rebuilds exactly from the stored rules. |
| What holds it back | Some hold details are dense blocks of marker calls that the bench must read slowly. | One rare Duffy marker combination is called unresolved as a judgment call, stated in the guide but not flagged to the director. | Debatable rule choices, such as calling one Fy(b) combination unresolved, sit in the guide and are not flagged to Luz for sign-off. |
| Why this grade | Recomputing the load from the raw files matched it completely. It handled the strand trap, mistyped barcode, donor merges and a likely sample swap, and told the bench what to do. Most professionals would slip somewhere. | I rebuilt the load from the raw files and got the same 249 specimens, holds and 11 changed predictions. Strand conversion, donor merges and repeats are right, nothing was renamed, and the bench gets clear instructions. | My independent recheck of calls, predictions and changed donors found no errors. The holds sheet spots a likely two-well swap and tells the bench what to do. Most professionals would slip somewhere in a job this intricate. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I rechecked every loaded result and prediction and found them right. The missing caution concerns one donor, whose weak Fy(b) reading follows the manufacturer's leaflet, and the covering message already tells Luz that Sara should wait.
- **Nothing** (the middle answer). I rechecked every loaded result, prediction and changed-donor entry against the source files, and all matched. The one uncertain donor follows the manufacturer's leaflet, and the covering message clearly flags it to the director.
- **Nothing**. I rechecked every loaded result, prediction and changed donor, and all were right. The one unflagged assumption on Sara's sheet follows the manufacturer's insert, and the covering message already tells Luz about it.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **5 minutes**. On Sara's sheet, mark KD2608209 as provisional: do not relabel until Luz confirms, because the test cannot show whether both DNA changes sit on one gene copy.
- **6 minutes** (counts). On Sara's relabeling sheet, mark donor KD2608209's row "do not relabel until Luz confirms" and reword its explanation to say the weak result assumes the two changes sit on separate gene copies.
- **6 minutes**. On the Changed predictions sheet, reword donor KD2608209's row to say weak Fy(b) assumes the two DNA changes sit on separate gene copies, and mark it "do not relabel until Luz confirms".

### Confirmed mistakes

Mistakes that matter:

1. The relabeling sheet lists donor KD2608209's change to weak Fy(b) as settled. The covering message says it rests on an unproven assumption and that Sara should wait. Her sheet carries no such warning, so she could relabel too early. *(missing)*

The verdict: The database, holds list and guide are accurate: rebuilding the load from the raw files gave the same specimens, genotypes and predictions. The one fault is that the relabeling sheet omits the message's warning to wait on one donor.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every loaded genotype was correctly converted between strands, and the likely swap of two wells was caught, explained and held rather than quietly fixed. | All 249 loaded specimens convert correctly from the new strand format, and every stored prediction follows from the rule tables. | Every new genotype was converted to the right strand, and all 30,701 predictions match an independent rebuild from the rules. |
| What holds it back | Sara's relabeling sheet shows donor KD2608209's weak Fy(b) as settled, while only the covering message tells her to wait. | Sara's relabeling sheet shows KD2608209 as settled weak Fy(b), while only the message to Luz says to wait. | Sara's relabeling sheet shows donor KD2608209's weak Fy(b) change as settled, while only the covering message tells her to wait. |
| Why this grade | My recheck of all 249 loaded specimens and every prediction found no errors. Holds are clear enough to act on, and the guide is properly updated. The one missing caution affects one donor and is in the covering message. | The database, rules, holds and guide are right and ready to use, and it caught a likely sample swap. One donor's caution is missing from the relabeling sheet, though the covering message flags it clearly. | The database, holds list and guide are correct and ready to use, and it caught a likely swapped pair of samples. One donor's caution is missing from the relabeling sheet, though the covering message gives it plainly. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the whole load from the September database, the three CSVs, the extract and Jack's email: 249 specimens loaded (90/89/70), 216 donors added, 2 merges. All 906 specimen rows and all genotype calls match the submission.
- Checked strand conversion, gene strand, transcript, HGVS and ref/var bases of all 24 EP24 markers against the product insert: all correct, including RHCE\_676 and RHCE\_733.
- Checked EC-24 and NTC on all three runs: controls pass.
- Rebuilt the holds with the 22 of 24 threshold and shared-marker comparison: same 10 new holds, 3 closed in this load, 1 September hold closed, 8 open. The C05/D05 swap evidence (18 and 17 shared markers) is confirmed.
- Enumerated every RS-2 and RS-3 rule combination against the insert: one rule fits each valid set of calls. The only difference from my reading is FY\_125 GA / FY\_m67 TC / FY\_265 CT, given as IND. This is documented, defensible, and no loaded donor is affected.
- Rebuilt all 30,701 predictions, including latest-specimen selection, NT fallback and merged donors: no differences.
- Recomputed the changed predictions: the same 11 changes in 10 donors, with matching ABO/Rh, specimens and calls.
- Recounted the summary totals: active donors 627 to 841, specimens 657 to 906, rare view 15 to 28 donors, 144 active EP18 donors reading V+. All correct.
- Compared the schemas: only two columns were added, nothing was renamed or removed, and integrity and foreign key checks pass.
- Compared guide v2.4 with v2.3 and viewed every page image: the version, appendices, strand text and RS-3 tables agree with the database, and the layout is readable.

Inspector 2:

- Rebuilt the whole load from the September database, the three exports, the donor extract and the plate notes: 249 specimens, 216 new donors and 2 merges, the same as submitted.
- Converted every EP24 call from plus to coding strand myself, RHCE\_676 and RHCE\_733 included: every stored genotype matches.
- Checked EC-24 and the NTC on all three runs: each has 24 of 24 called and NC throughout, and the calls agree with the insert table.
- Checked the holds (LOWCALL at 22 of 24, DISCORD, NOREG): 10 new, 4 closed, 8 open, with matching wells, counts and marker differences.
- Tested the C05/D05 swap: each specimen matches the other donor's file specimen at every shared marker (18 of 18 and 17 of 17).
- Checked the NOREG DIN: it is absent from the extract, and the nearest extract DIN differs by two digits with no adjacent swap.
- Ran all RS-3 rules over every combination of calls for each antigen: exactly one rule fits each, and results agree with the insert. RS-2 is unchanged.
- Recalculated all 30,701 predictions with the most-recent-specimen rule: no differences. Donors not in this load are untouched.
- Recalculated changed predictions: the same 11 changes in 10 donors, with the same specimens and calls.
- Rare donor view: 15 donors before and 28 after, as stated. 144 active donors still read V+ under RS-2, as stated.
- Compared the schema: only assay.export\_strand and marker.gene\_strand were added, nothing was renamed or removed, and integrity and foreign key checks are clean.
- Checked gene strands, transcripts, variants and probes for all 24 markers against the insert: all match in the database and in guide Appendix B.
- Compared guide v2.4 with v2.3 and with the database: rules, thresholds, appendices, version row and footer are updated and consistent.
- Looked at all page images of the guide and workbook: everything is readable, with no cut-off or overlapping content.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Specimens loaded: 249 of 260 sample wells (90 from R26-031, 89 from R26-033, 70 from R26-036). Follows from matching cleaned DINs to the donor extract (with Jack's correction of R26-033 A11 to W097826267564), needing 22 of 24 markers called, and holding discordant repeat donors. All three EC-24 controls match the insert and all NTCs are NC.
   - The work **agrees**
2. Database after the load: 906 specimens (657 + 249), 17,802 genotype rows (11,826 + 249 x 24), 865 donor rows (649 + 216 added) of which 841 active, 22 inactive, 2 merged. The 7 extract DINs not yet run are not loaded, nor are their donors. Reference rows: 24 markers, 37 antigens (Hy 014004 and Joa 014005 added as high prevalence), EP24 with rule set RS-3, EP18 retired\_on 2026-09-15.
   - The work **agrees**
3. Holds: 10 opened in this load (6 LOWCALL, 3 DISCORD, 1 NOREG). Three October holds are closed by repeats that passed in R26-036 (W097826263598, W097826266935, W097826267452), and the September hold W097826254531 also closes. Eight stay open: LOWCALL W097826268218 (16/24 on both R26-031 and R26-036), W097826266985 (15/24), W097826277706 (19/24) and September's W097826252219; DISCORD W097826266286, W097826270322, W097826269695; NOREG W097826270708 (R26-033 E08, not in the extract).
   - The work **agrees**
4. Discordant repeats: W097826266286 (KD1198460) differs only at JK c.838, GA on file and GG now. W097826270322 (R26-033 C05, KD2589692) and W097826269695 (R26-033 D05, KD2312918) sit in adjacent wells and each matches the other donor's filed genotype at every shared marker called in both, which points to a swap of the two samples.
   - The work **agrees**
5. Strand conversion: EP24 calls for minus-strand genes (GYPA, GYPB, RHCE, KEL, SLC4A1, ACHE, ART4) must be complemented before storage, including RHCE c.676G>C and c.733C>G. Correct stored RHCE\_676 counts for the 249 new specimens are GG 180, GC 63, CC 3, NC 3.
   - The work **agrees**
6. Merges: KD1256326 into KD2217604 (a new donor row) and KD1863839 into KD1088339 (already on file). Specimens W097826102903 and W097826100984 move to the surviving donors, the retired records are set to merged and their predictions deleted.
   - The work **agrees**
7. Changed predictions: 11 changes in 10 donors. V + to - in KD1146159, KD1941962, KD2526760, KD2598381 (c.733CG with c.1006GT). S + to - in KD1208123, KD1447219, KD1944836, KD2217604 (previously on file as KD1256326), from GYPB c.230T or c.270+5T. U + to +w in KD1208123. Fyb + to +w in KD2608209 and KD1240470 (c.265CT with no normal expressed FY\*B).
   - The work **agrees**
8. Rare donor view after the load: 29 rows for 28 donors, up from 15 and 15. The 14 new rows are Hy- Jo(a-) KD2855571 (two rows), Jo(a-) KD2336717 and KD2024072, U- KD1334692, KD1587416 and KD1829272, U+w KD1208123, KD1339938, KD1473763 and KD1932920, Js(b-) KD1369553 and KD1717886, and Yt(a-) KD1493299. No prediction is IND. predicted\_phenotype has 30,701 rows.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
