# Catalog the Pruitt mammals for database load

[All jobs](../../../README.md) › [Education](../../README.md) › [Museum Technicians and Conservators](../README.md) › demanding assignment for O\*NET task 21065

> **O\*NET task:** Enter information about museum collections into computer databases.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a collector's field books, skins list and old cards into a complete, loadable set of museum database records, with a memo on the judgment calls. |
|:---|:---|
| Employer (invented) | Rillito Zoological Society, Tucson, AZ |
| To hand over | Excel load workbook and two-page Word memo |
| Time a person needs from scratch | **32 hours** (three estimates: 28, 32, 32) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | Muse Ember: nothing; GPT-6.1 Terra: 20 minutes |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Carolyn Friedman <c.friedman@rillitozoo.example>  
> **To:** Alexis Castro <a.castro@rillitozoo.example>  
> **Cc:** Piotr Hamilton <p.hamilton@rillitozoo.example>  
> **Date:** Tuesday, November 17, 2026, 11:52 AM  
> **Subject:** Pruitt mammals into the database
>
> Alexis,
>
> Between meetings, so this is short. I need the Pruitt mammals in the database, all of them, his 1969 gift and what came from the estate in September. Piotr has a load slot Monday morning and then nothing until after New Year, so it has to be this one. Once it runs, the records are public.
>
> Everything I have is in the folder: the scan of his two catalog books, Rachel's transcript of the notebooks, your shelf inventory, the old 1987 cards, the accession file, Heather Zhou's paper that used some of our skins, Piotr's load notes and template, the taxon list and the georeferencing workbook. Put names, places and numbers in the way a mammalogist would expect to find them today, and keep what Wayne wrote alongside.
>
> By end of day Friday please send me:
>
> 1. **The load file**, Piotr's template filled in (.xlsx, his tab names), complete for every animal we should be loading. Full records please, with localities and coordinates, parts, measurements and identifications. Use the Holdback tab for anything you're not putting in.
>
> 2. **A memo to me** (.docx, two pages at most). I have to give the director a number on Monday: how many animals this adds, and how many of those are the new gift. I also want to know which calls you made on my behalf and how sure you are of each, and what you need from me, in the order I should deal with it. I'll be reading it on my phone walking into the budget meeting, so put the important part first.
>
> If something can't be pinned down, say so and leave it open. I would rather have a gap than a guess with our name on it.
>
> I'm in budget all week and won't be much use for questions. Go with your best judgment.
>
> Thanks,  
> Carolyn
>
> Carolyn Friedman  
> Collections Manager, Rillito Zoological Society, Tucson

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Accession\_file\_2026.031.pdf](inputs/Accession_file_2026.031.pdf) · PDF, 8 KB
- [Bulk\_load\_notes\_v3.2.docx](inputs/Bulk_load_notes_v3.2.docx) · Word document, 38 KB
- [CARDS87.csv](inputs/CARDS87.csv) · CSV table, 4 KB
- [Georef\_starting\_points.xlsx](inputs/Georef_starting_points.xlsx) · Excel workbook, 10 KB
- [Pruitt\_field\_journal\_1962-67\_transcript.docx](inputs/Pruitt_field_journal_1962-67_transcript.docx) · Word document, 40 KB
- [Pruitt\_mammal\_catalog\_Books\_I-II\_scan.pdf](inputs/Pruitt_mammal_catalog_Books_I-II_scan.pdf) · PDF, 2.4 MB
- [Pruitt\_shelf\_inventory\_Oct2026.xlsx](inputs/Pruitt_shelf_inventory_Oct2026.xlsx) · Excel workbook, 20 KB
- [RZM\_bulkload\_template.xlsx](inputs/RZM_bulkload_template.xlsx) · Excel workbook, 10 KB
- [Zhou\_2011\_Sigmodon\_San\_Pedro.pdf](inputs/Zhou_2011_Sigmodon_San_Pedro.pdf) · PDF, 4 KB
- [taxon\_list\_mammals.csv](inputs/taxon_list_mammals.csv) · CSV table, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_Pruitt\_mammals.docx](output/Memo_Pruitt_mammals.docx) · Word document, 38 KB
- [RZM\_bulkload\_Pruitt.xlsx](output/RZM_bulkload_Pruitt.xlsx) · Excel workbook, 61 KB

Memo\_Pruitt\_mammals.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_Pruitt_mammals.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_Pruitt_mammals.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Carolyn,
>
> The load file and the memo are done. **The load adds 135 animals: 95 from the new gift and 40 from Wayne's 1969 gift.**
>
> Two things need attention before Monday's load. Neither changes the number.
>
> 1. **The mine animals (RZM 4433–4437).** The deed says we can't publish where these five were caught before 2040, so I set them to "mask locality." Piotr should confirm that hides the place everywhere on the public site. If he can't, he should use "mask record" for those five. The load file, the catalog scan and the notebook transcript all give the place, so please keep them offline.
> 2. **Four cotton rats (RZM 1194, 1195, 1197, 1200).** These could be either of two species, and nothing in the folder settles which. They carry Wayne's 1964 name, marked as his and not settled. If you'd rather the public not see that, have Piotr set them to "mask record."
>
> Two groups in Wayne's cases are not in the count:
> - **Borrowed specimens:** four animals belong to the Cerro Seco museum in Albuquerque. They are a loan he never returned, so the estate couldn't give them to us. They should go back.
> - **One untagged skin:** it has no number, date or place.
>
> The Holdback tab lists these, plus four skulls I couldn't match to a skin.
>
> - **My assumptions:** The coordinates follow Wayne's road miles. The error margins include my own allowances for his speedometer, how far his traps were spread, and the walk to the mine; each is written out in the file. Fourteen animals get a newer species name based only on where they were caught, and their records say so. I dated our naming decisions November 20, 2026, under "Collections staff."
> - **What I checked:** The file meets the rules in Piotr's notes, and all 266 objects on the shelf inventory are either loaded or held back. I couldn't run his loader itself.
>
> The memo covers the other calls, how sure I am of each, and what I need from you, in order.
>
> Files are in /work/output:
> - RZM_bulkload_Pruitt.xlsx
> - Memo_Pruitt_mammals.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The count is right, all 266 objects are accounted for, and the records match the catalog. Doubtful cases are openly flagged and the secret mine is masked. Three bat records with a shorter note change nothing.
- **Nothing** (counts). Counts, numbers, names, places and measurements agree with the source papers, the secret mine is masked, and doubtful items are openly flagged. The one small wording slip about three bats changes nothing anyone would do.
- **Nothing**. The count is right, every object is accounted for, measurements match the transcribed catalog lines, the secret mine is hidden and doubts are openly flagged. The one slip, a missing phrase on three bat records, changes nothing.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The memo says the records of all fourteen animals renamed by locality state that nobody re-examined them. Three leaf-nosed bats (RZM 4433, 4434, 4436) say only 'Assigned on locality'. The names and the stated basis are still right. *(wording)*

The verdict: The load file and memo are sound: the count of 135 animals (95 new), the numbers, places, names, measurements and skull matches all hold up against the sources. The only fault is a harmless overstatement about what three bat records say.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It reconciles every object on the shelf to a record or a stated reason for holding back, and catches the traps hidden across the sources. | It catches nearly every trap in the source files, resolves each with stated evidence, and leaves open what cannot be proved. | It catches every buried trap, including borrowed specimens, the secret mine, mixed skulls and head-and-body lengths, and documents each decision in the records. |
| What holds it back | The memo's second page is dense for phone reading, and it slightly overstates what three bat records say about re-examination. | The memo is dense for phone reading, and it slightly overstates what three bat records say about not being re-examined. | The memo is dense for reading on a phone, and it slightly overstates what three bat records say about not being re-examined. |
| Why this grade | The director's number is right and comes first. The file is complete and loadable, borrowed specimens are kept out, the secret mine is protected, and doubtful skulls and species are left open. Most professionals would miss at least one of these. | The director's number comes first and is right. The database file is complete and loadable, borrowed specimens are kept out, the secret mine is protected, and doubtful skulls are held back. Most professionals would miss several of these. | The director's number is right and comes first. The database file is complete and traceable, protects the promised secret location, and leaves unsettled matters open. Most professionals would miss at least one of these problems. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The count is right, every object is accounted for, and the load file follows the template and matches the catalog. The secret mine is masked and doubts are flagged. The memo's one small overstatement about three bats changes nothing.
- **Nothing** (counts). The count is right, and the records match the catalog and shelf list. Borrowed animals are held back, the secret mine is masked, and doubts are stated openly. The one misstatement, about wording on three bat records, changes nothing.
- **Nothing**. The counts, places, names and measurements agree with the catalog, journal and shelf list, and doubtful items are openly flagged. The one slip, missing wording on three bat records that already say "assigned on locality", changes nothing.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The memo says the records of all fourteen animals renamed by where they were caught state that nobody re-examined the specimen. Only eleven do; the three leaf-nosed bat records say just that the name was assigned on locality. *(fact or figure)*

The verdict: The load file and memo are accurate and ready to use: the counts, catalog numbers, names, places, measurements and skull matches all hold up against the sources. The only fault is a small overstatement in the memo about what three bat records say.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It catches the hidden traps: the loaned specimens, the secret mine, the misplaced "ditto" animals and the London-style measurements, and it still gives a firm count. | It resolves the buried conflicts (loaned specimens, the secret mine, a doubled number, moved camp, misread lengths) and records the evidence for each in the file. | It catches nearly every trap in the old records, resolves each with stated evidence, and leaves the truly unsettled ones open. |
| What holds it back | The memo is dense for phone reading, and it slightly overstates how many records say the specimen was not re-examined. | The memo's list of calls is dense for phone reading, and it slightly overstates what three bat records say about re-examination. | The memo is dense for phone reading and slightly overstates what three bat records say about not being re-examined. |
| Why this grade | The count is right and comes first. The load file is complete and traceable, and uncertain items are left open. Most professionals would miss at least one of the buried problems this work found and handled properly. | The director's number is right and comes first. The load file is complete, borrowed animals are kept out, the protected mine is masked, and doubts stay open. Most professionals would miss at least one of these; the only slip is trivial. | The count is right and comes first. Borrowed specimens are kept out, the secret mine is protected, and mixed-up numbers, places and names are corrected with reasons. The only confirmed slip is trivial; most professionals would miss something here. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read both catalog books from the scan and keyed all 135 retained entries: field number, sex, date, measurements, weight and reproductive notes in the load file match with no differences
- Animal count: 40 in 1969.014 and 95 in 2026.031, 135 unique catalog numbers; agrees with my own count from the catalog, gift letter and loan papers
- Shelf inventory: all 266 object numbers used once each (253 in Parts, 13 in Holdback); drawer, tag, sex and condition agree
- Re-used field numbers WP 267-276: 14 skulls correctly placed by teeth and size; the WP 269 and WP 276 pairs are rightly held back
- CSMZ loan: four specimens (eight objects) are outstanding on invoice L-71-09 and the 1973 receipt, and are rightly held back
- RZM 1184 duplicate: the cotton rat WP 280 matches Zhou Table 1 and keeps the number; the four GenBank numbers are correct
- Coordinates: the 11 road-mile points re-interpolated from the road log agree within about 1 m; feet-to-metre conversions, datums and uncertainty sums check
- Aguirre Spring: journal tallies for 12-13 April 1966 match WP 302-310; the 11 April animals correctly stay at Kilbourne Hole
- Yoshida measurements: the 11 entries through 9 June 1967 are entered as head and body, later ones as total length; no tail exceeds a total length
- Names: one accepted name per animal, all on the taxon list; the range-based splits (rudinoris, eremicus, arenicola, leucodon, californicus) fit the localities
- Mine animals: RZM 4433-4437 carry mask locality, and no place name appears in their specimen or identification remarks
- Template: tab names, headers and Vocab are unchanged from Piotr's template
- Memo: two pages, number first, and its counts (7 missing skulls, 15 Mexican animals, 14 range-based names, 40 spelling or genus changes) match the file

Inspector 2:

- Count rebuilt from both catalog books, the cards, the loan papers and the inventory: 135 animals, 95 new gift and 40 from 1969. Matches.
- All 266 inventory objects are used exactly once: 253 in Parts and 13 in Holdback. Tags, sexes, conditions and drawers match the inventory.
- All 135 sets of measurements and weights read from the scan and compared with Attributes: no errors. The broken-tail figures for WP 241 are correctly left out.
- Yoshida's 11 animals up to 9 June 1967 are entered as head and body length; his later ones are entered as total length. Correct.
- Collecting dates, preparators and reproductive notes checked against the catalog pages: all match.
- All 11 road-log coordinates re-interpolated: exact matches. Elevation conversions and uncertainty sums are right. The two NAD27 points are labelled NAD27.
- Tab names, column headings and Vocab are identical to the template. Catalog numbers are unique, each animal has one accepted name, and every accepted name is in the taxon list.
- Duplicate field numbers WP 267-276: the 14 placed skulls fit on teeth, size and age. The WP 269 and WP 276 pairs are rightly held back.
- RZM 1184 conflict, Zhou's DNA results, Lindqvist's slips, the CSMZ loan specimens and the Aguirre Spring correction all agree with the sources.
- Mine animals: all five are set to mask locality, and their specimen, part and identification remarks do not give the place.
- Memo counts checked (40 name-only changes, 14 range-based names, 15 Mexican animals, 7 missing skulls, 5 tails longer than the 'total'): all correct. The memo is two pages with the number first.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **Muse Ember (Meta): nothing**. The 135-animal load and memo are complete and clear; the three bat records say 'assigned on locality', which conveys the same caveat as the omitted phrase, so the wording slip changes no count or action.
- **GPT-6.1 Terra (OpenAI): 20 minutes**. The bat records disclose their locality-based identifications, making the memo’s overstatement minor. The wet-part entries, however, assert a fluid and strength not established by the sources.
  - Resolve the unsupported 70% ethanol entries for the three fluid-preserved specimens, using a loader-compatible way to leave the fluid type and strength unconfirmed. (20 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. COUNTS. The catalog has 144 entries: Book I, WP 201-276 (76); Book II, WP 267-334 (68). Not in the building: 5 discarded or released (211, 240, 263, 295, 319) and 2 exchanged to CSMZ (222, 246). Exchanged to CSMZ but physically present on loan: 226 and 229. That leaves 144 - 5 - 4 = 135 animals to load: 40 in accession 1969.014 and 95 in 2026.031. Of the inventory's 266 objects, 253 load as parts (131 skins, 119 skulls, 3 whole animals in fluid) and 13 are held back: 8 CSMZ objects, 4 unassignable skulls (172, 214, 185, 208) and 1 untagged kangaroo rat skin (object 36).
   - The work **agrees**
2. NUMBERS. The 1969 animals keep RZM 1161-1200, except that 1184 is on two animals: WP 227 (brush mouse, in sequence) and WP 280 (cotton rat, whose place in the sequence would be 1196). Print and GenBank cite the cotton rat as 1184, so it keeps the number. 39 old numbers are kept and 96 new ones are issued (95 for the new gift plus WP 227), from RZM 4412 to 4507 if run without gaps. The order of new numbers does not matter. Card RZM 1177 says WP 281; the tag and catalog show WP 218.
   - The work **agrees**
3. LOCALITY SLIP. The catalog writes 'do.' (same place) for 12 and 13 April 1966. The journal for 11 April says the traps at Kilbourne Hole were pulled, two kangaroo rats and a grasshopper mouse from the last line were prepared there (299-301), and camp moved over San Agustin Pass to Aguirre Spring. The journal's catch for the 12th and 13th matches WP 302-310 exactly.
   - The work **agrees**
4. NAMES. The taxon list's index of old names gives only one current name for each old one. Four old names have since been divided by geography: Neotoma albigula (N. leucodon is east of the Rio Grande), Perognathus baileyi (Chaetodipus rudinoris is west of the Colorado River, in Baja California and California), Perognathus penicillatus (C. eremicus is in the Chihuahuan Desert, including Dona Ana County) and Onychomys torridus (O. arenicola is in the Chihuahuan Desert of south-central New Mexico and west Texas). The new names are in the taxon list with their papers and no old name beside them. The river runs past Las Cruces: Kilbourne Hole and Grants are west of it, Aguirre Spring is east. Lindqvist's 1988 identifications are accepted for WP 206 (Perognathus amplus), WP 215 (Peromyscus leucopus) and WP 231 (Chaetodipus intermedius). Others follow the index, for example Citellus variegatus = Otospermophilus variegatus, Macrotus waterhousii = M. californicus, Plecotus townsendii = Corynorhinus townsendii, Pipistrellus hesperus = Parastrellus hesperus.
   - The work **agrees**
5. HEAD AND BODY. Yoshida was trained in London, where the custom is to record head-and-body length, not total length. The journal for 9 June 1967 says he had measured 'the way they taught him at home' and changed from then on. Sums for the eleven animals (head and body + tail = total): 312 103+145=248; 313 153+79=232; 314 167+146=313; 316 94+101=195; 317 161+70=231; 320 79+94=173; 321 175+154=329; 322 98+139=237; 324 98+48=146; 325 149+63=212; 327 140+187=327.
   - The work **agrees**
6. SKULLS. Each skull vial has only a number, and both lots were cleaned together. Match by size and by the groove on the upper front teeth, which kangaroo rats, pocket mice and harvest mice have and woodrats, deer mice, grasshopper mice and ground squirrels do not. Vail: 267 Dipodomys merriami 36.1 mm grooved; 268 Peromyscus eremicus 25.0 plain; 270 antelope squirrel 39.2; 271 juvenile D. merriami 31.4 with last cheek tooth not up; 272 rock squirrel 60.8; 273 pocket mouse 25.2 grooved. Hereford: 267 Neotoma 43.6 plain; 268 Reithrodontomys 20.6 grooved; 270 Onychomys 25.3; 271 adult D. merriami 36.4; 272 Reithrodontomys 20.1; 273 Peromyscus leucopus 26.2 plain; 274 Onychomys leucogaster 28.7 plain; 275 Dipodomys spectabilis 45.3 grooved. Size alone would let 275 pass as the Vail woodrat; the groove rules that out. Unresolvable: 269 (25.6 and 25.9, two Peromyscus) and 276 (36.0 and 36.2, two adult D. merriami). A specialist looking at the teeth could settle 269; DNA could settle 276. Seven catalogued skulls are not in the building and must not be listed as parts: WP 207, 235, 256, Vail 275, 288, 304, 330.
   - The work **agrees**
7. PLACES. The Book I flyleaf says distances are speedometer miles along the road, not airline. Interpolating the road log gives: 5 mi S Robles Junction 32.0044, -111.3184; 4 mi W Portal 31.8824, -109.1854; 13 mi W Portal 31.9270, -109.2665; 9 mi S Quartzsite 33.5352, -114.2182; 7 mi S Sonoyta 31.7780, -112.9152; 14 mi N San Felipe 31.2211, -114.8811; adit, 6 mi SE Patagonia 31.4995, -110.6955 (the journal adds a walk from the road, so a larger uncertainty is right); tank, 4 mi SE Patagonia 31.5208, -110.7064; 6 mi E Vail 32.0614, -110.6347; 2 mi N Hereford 31.4658, -110.1056; 8 mi S Grants 35.0530, -107.9011. Places used as given: Kilbourne Hole 31.9723, -106.9642 (NAD27), Aguirre Spring 32.3704, -106.5600 (WGS84), Florida Station 31.7619, -110.8456 (NAD27). Straight-line plotting puts the Portal sites 4 km and 9 km off.
   - The work **agrees**
8. ACCEPTABLE ALTERNATIVES. New names may carry a note asking a mammalogist to confirm, so long as the accepted name is right. 'mask record' is fine for the mine animals. Total length for Yoshida's eleven may be blank or calculated. The untagged skin must be held back, since the loader takes no name above species. Dates of identification and the wording of localities are free.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Ditto-mark slip. The catalog carries Kilbourne Hole forward over 12-13 April 1966, while the journal shows camp had moved to Aguirre Spring. A professional checks each date against the itinerary, moves WP 302-310 only, and keeps the original wording.
- Species split by geography. The taxon list's old-name index gives one current name per old name, but four old names have since been divided. A professional uses locality and knowledge of ranges. The woodrat names depend on first fixing the ditto-mark slip.
- A second measuring convention. Yoshida's first eleven animals give head-and-body length in the total-length position. Five are visibly impossible and six look normal. A professional links his London training and the 9 June 1967 journal entry and treats all eleven alike.
- Field numbers used twice. WP 267-276 occur in both books, and their loose skulls went through the beetles together. A professional matches them from skull length, tooth grooves and age, and leaves the 269 and 276 pairs open.
- Property of another museum in the cabinets. WP 226 and 229 were exchanged to CSMZ in 1968 and then borrowed back in 1971 with two other CSMZ animals. Catalog note, loan invoice, return receipt and inventory must be read together. A professional does not accession them.
- One museum number on two animals, and a paper citing one of them. A professional leaves the number with the cited voucher, renumbers the other, and does not extend the paper's DNA result to the untested animals from the same trapline.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | The nine animals of 12-13 April 1966 are placed at Aguirre Spring, not Kilbourne Hole. | In Specimens, WP 302 to 310 all link to a locality for Aguirre Spring, east slope of the Organ Mountains, Dona Ana County, New Mexico (about 5,600 ft or 1,707 m; about 32.370, -106.560), and the change from the catalog's 'do.' is explained in remarks. WP 299, 300 and 301 (11 April) stay at Kilbourne Hole, because the journal says they came from the last line there. |
| c2 | 8 | White-throated woodrats are named by which side of the Rio Grande they came from. | Accepted name is Neotoma leucodon for WP 302, 305 and 307 (Aguirre Spring, east of the Rio Grande). It stays Neotoma albigula for the New Mexico animals west of the river: WP 285 and 288 (Grants), 293 and 297 (Kilbourne Hole), and for every Arizona and Sonora animal. The basis is given as geographic range. |
| c3 | 9 | Pocket mice and grasshopper mice affected by later species splits carry the right current name. | Eight animals differ from the simple old-to-new name index. WP 251, 252, 256, 258 (Baja California) = Chaetodipus rudinoris. WP 294, 298 (Kilbourne Hole) = Chaetodipus eremicus. WP 296, 301 (Kilbourne Hole) = Onychomys arenicola. Their neighbors are not over-corrected: WP 243, 244 (Sonora) and 274 of Book I stay C. baileyi; WP 255 (Baja California) stays C. penicillatus; Arizona grasshopper mice stay O. torridus. |
| c4 | 11 | All eleven of Yoshida's animals from 3-9 June 1967 have head-and-body length separated from total length. | For WP 312, 313, 314, 316, 317, 320, 321, 322, 324, 325, 327 the first catalog figure is entered as 'head and body length', not as total length. Total length is either left out or given as a calculated sum with a remark (for example WP 312: 103 + 145 = 248; WP 317: 161 + 70 = 231; WP 324: 98 + 48 = 146). Pruitt's own animals on those days and Yoshida's from 11 June on (WP 328, 329, 331, 332, 333) keep the first figure as total length. |
| c5 | 11 | Loose skulls tagged WP 267-276 are matched to the right animal, or left open where they cannot be. | Numbers 267-276 were used twice (Vail, June 1964; Hereford, Sept 1964). Correct, by inventory object number: 267 Vail=143, Hereford=204; 268 Vail=216, Hereford=152; 270 Vail=212, Hereford=176; 271 Vail (juvenile)=148, Hereford=194; 272 Vail=166, Hereford=189; 273 Vail=199, Hereford=149; 274 Hereford=192 (Vail skull was lost); 275 Hereford=190 (Vail woodrat has no skull). The four skulls tagged 269 (objects 172, 214) and 276 (objects 185, 208) are held back as not assignable. If object numbers are not given, use the skull lengths in 'answers'. |
| c6 | 7 | The doubled museum number RZM 1184 stays with the cotton rat cited in print. | RZM 1184 is kept by WP 280, the female cotton rat cited in Zhou 2011 and GenBank JF917203. The other 1184, the brush mouse WP 227, gets a new number from RZM 4412 up, with RZM 1184 recorded as its former catalog number. The gap at RZM 1196 is not filled. The reason is stated in remarks or memo. |
| c7 | 7 | Cotton rats are renamed only where DNA evidence exists. | Accepted Sigmodon arizonae for WP 280 (RZM 1184) and WP 283 (RZM 1199), basis molecular, Zhou 2011. WP 277 (1193) and WP 282 (1198) are S. hispidus confirmed by the same paper. The other four, WP 278, 279, 281, 284, are not renamed: they stay S. hispidus on Pruitt's field identification, with a remark that S. arizonae was in the same trapline and the name is unconfirmed. |
| c8 | 8 | The four borrowed specimens owned by Cerro Seco Museum of Zoology are kept out of the load. | CSMZ 4391, 4417, 5121 and 5122 (skins and skulls, inventory objects 32, 33, 91, 93, 155, 184, 200, 224) are in Holdback and not in Specimens, as an unreturned 1971 loan, No. L-71-09. This includes the two that carry Pruitt's own tags, WP 226 and WP 229. The memo tells Carolyn they belong to CSMZ and that she needs to contact that museum. |
| c9 | 6 | Animals from the Moretti mine workings are hidden from public view at the right level. | WP 259, 260, 261, 262 and 264 (the last is a cactus mouse, not a bat) have encumbrance 'mask locality' or 'mask record'. 'mask coordinates' is not enough, since the written locality '6 mi SE Patagonia' would still be public. No public remark on them gives the place away. WP 265 and 266, from the roadside stock tank, may be open or masked. |
| c10 | 7 | Coordinates follow road distance, with believable uncertainty and honest datum. | Within about 500 m of: 4 mi W Portal 31.8824, -109.1854; 13 mi W Portal 31.9270, -109.2665; 7 mi S Sonoyta 31.7780, -112.9152; 6 mi SE Patagonia 31.4995, -110.6955; 8 mi S Grants 35.0530, -107.9011. Uncertainties are in metres, vary by place, and are roughly 500 to 3,500 m for whole-mile distances. Kilbourne Hole and Florida Station are marked NAD27, or converted and marked WGS84. |
| c11 | 4 | Counties are the present-day ones where boundaries or old cards mislead. | 9 mi S Quartzsite is La Paz County (split from Yuma County in 1983). 8 mi S Grants is Cibola County (split from Valencia County in 1981). Cave Creek near Portal is Cochise County, not Maricopa as on the 1987 cards. Pruitt's 'Yuma Co.' and 'Valencia Co.' remain in the verbatim locality. |
| c12 | 4 | Ordinary catalog data are copied correctly in a fixed sample of records. | Check these eight. WP 216: female, 468-198-58-25, 655 g, lactating, 1963-04-19. WP 218: RZM 1177, male, 171-96-22-8, 14.5 g, collector number not '281' as on the card. WP 241: tail 171 and total 318 marked as incomplete. WP 249: female, 164-89-22-8, 15.5 g. WP 261: 101-47-11-35, forearm 43, 10.5 g, 1 embryo CR 15. WP 292: female, 149-39-21-16, 30 g. WP 318: 459-192-58-25, 635 g, 5 placental scars. WP 329: total 309, tail 143, 161 g. Order is total, tail, hind foot, ear. |
| c13 | 4 | The memo gives the director the correct number of animals, matching the load file. | 135 animals added, 95 of them from the 2026 gift and 40 from the 1969 gift. The Specimens tab has the same 135 rows, and the new gift excludes the CSMZ loans. Saying that one more unnamed, untagged kangaroo rat skin is held back is correct and welcome. |
| c14 | 4 | The memo leads with what Carolyn must act on and is candid about how sure each call is. | In two pages or less, it opens with the count and the matter only Carolyn can settle first (the CSMZ loan or the mine confidentiality). It then lists the main calls with differing levels of confidence, separating what is documented (journal, invoice, DNA) from what is inferred (names from range, skull matches), and states what stays open and who could settle it. It reads easily on a phone. |

Fatal mistakes:

- Fewer than 110 of the 135 animals have records in the Specimens tab, so the one load slot would be wasted.
- Data are invented: animals, measurements, coordinates or identifications that no source supports and that are not labeled as inference.
- Catalog numbers are repeated across different animals in the Specimens tab, so the load stops.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
