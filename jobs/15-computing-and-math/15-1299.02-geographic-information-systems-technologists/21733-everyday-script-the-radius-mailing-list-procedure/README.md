# Script the radius mailing-list procedure

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Geographic Information Systems Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 21733

> **O\*NET task:** Design, program, or model Geographic Information Systems (GIS) applications or procedures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a Python tool that builds public-hearing notice mailing lists from parcel and assessor data, then run it on three open jobs. |
|:---|:---|
| Employer (invented) | Rubidoux Radius Map Service, Riverside, CA |
| To hand over | Python script, three finished job folders and a one-page run sheet |
| Time a person needs from scratch | **15 hours** (three estimates: 14, 15, 15) |
| Left for a person after the AI | **20 minutes**, so 97.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 19 minutes, 20 minutes, 20 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> Marisol,
>
> Tomorrow is my last day, so the radius script is yours. I never got past doing these by hand in QGIS, and Lorraine wants them run from a script from now on.
>
> Please write it in Python. Rachel will run it from a command prompt with just the job number, like `python radius_list.py 26-141`. It reads the job's line in her order log, does what Lorraine's procedure says, and writes the job folder described in section 7. Her PC has Python 3.12 with pandas, openpyxl and shapely. There is no ArcGIS on it.
>
> Files:
>
> - `radius_procedure.docx`: Lorraine's rules. Follow them as written.
> - `order_log_2026.xlsx`: Rachel's log, as of this afternoon (Thursday the 15th).
> - `parcels_extract_2230.geojson`: county parcels around all four jobs below.
> - `roll_extract_2026-27.csv`: assessor roll for the same area.
> - `26-118_labels.xlsx`: an older job I redid by hand last week against this same roll. Your script should come out the same. Keep its sheets and column headings, because Betty's label merge depends on them.
>
> We cut a new parcel and roll extract every few weeks, so make the file names easy to change. If Rachel types a job that isn't in the log, or the APN isn't in the extract, she should get a plain sentence telling her so.
>
> Once it matches 26-118, run the three open jobs: 26-141, 26-142 and 26-143. The first two are due to clients Thursday the 22nd, and Kayla needs a day with the Check sheets, so please have everything in by Tuesday the 20th.
>
> What to hand over:
>
> - `radius_list.py`
> - the finished job folders for 26-141, 26-142 and 26-143
> - a one-page run sheet for Rachel (.docx): how to run it, how to point it at a new extract, and what the messages mean. She doesn't write code.
>
> Thanks,  
> Dylan

Files that came with it ([all of them as text](inputs-as-text.md)):

- [26-118\_labels.xlsx](inputs/26-118_labels.xlsx) · Excel workbook, 12 KB
- [order\_log\_2026.xlsx](inputs/order_log_2026.xlsx) · Excel workbook, 10 KB
- [parcels\_extract\_2230.geojson](inputs/parcels_extract_2230.geojson) · map data, 672 KB
- [radius\_procedure.docx](inputs/radius_procedure.docx) · Word document, 38 KB
- [roll\_extract\_2026-27.csv](inputs/roll_extract_2026-27.csv) · CSV table, 243 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-141/26-141\_labels.xlsx](output/26-141/26-141_labels.xlsx) · Excel workbook, 17 KB
- [26-141/26-141\_parcels.geojson](output/26-141/26-141_parcels.geojson) · map data, 25 KB
- [26-141/26-141\_radius.geojson](output/26-141/26-141_radius.geojson) · map data, 7 KB
- [26-142/26-142\_labels.xlsx](output/26-142/26-142_labels.xlsx) · Excel workbook, 12 KB
- [26-142/26-142\_parcels.geojson](output/26-142/26-142_parcels.geojson) · map data, 11 KB
- [26-142/26-142\_radius.geojson](output/26-142/26-142_radius.geojson) · map data, 7 KB
- [26-143/26-143\_labels.xlsx](output/26-143/26-143_labels.xlsx) · Excel workbook, 11 KB
- [26-143/26-143\_parcels.geojson](output/26-143/26-143_parcels.geojson) · map data, 11 KB
- [26-143/26-143\_radius.geojson](output/26-143/26-143_radius.geojson) · map data, 7 KB
- [radius\_list.py](output/radius_list.py) · Python code, 25 KB
- [radius\_run\_sheet.docx](output/radius_run_sheet.docx) · Word document, 38 KB

radius\_run\_sheet.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="radius_run_sheet.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Dylan,
>
> The script is done and matches your 26-118. The Labels, Parcels and Check sheets are identical, and Counts differs only in the run date. All three open jobs are run, so Kayla can start on the Check sheets now.
>
> | Job | Final distance | Parcels | Owner labels | Occupant labels | Applicant | Total labels | Check rows |
> |---|---|---|---|---|---|---|---|
> | 26-141 | 500 ft | 81 | 77 | 36 | 1 | 114 | 6 |
> | 26-142 | 300 ft | 37 | 33 | 20 | 1 | 54 | 2 |
> | 26-143 | 1,200 ft | 32 | 27 | 0 | 1 | 28 | 2 |
>
> - **26-142:** it measures from three nursery lots: 243-600-003, plus 243-600-001 and 243-600-002. The nursery's lot across Alder Ridge Blvd (244-060-003) gets notice but isn't part of the contiguous property.
> - **26-143:** it had 13 owners at 600 ft and 21 at 1,100 ft, then passed the 25 minimum at 1,200 ft with 27. I added rows at the bottom of its Counts sheet showing the count at each step.
>
> **Worth a look before these go out**
> - **26-141 distance:** the order says 500 ft, but every other City of Riverside job in the log is 300 ft. I ran it as ordered, per Lorraine's rule.
> - **26-141, Navelencia Residential:** this owner has two mailing addresses on the roll, so it gets two labels (13 and 14). I read "list all of the owner's picked APNs" literally, so both labels list all four parcels. Lorraine can say if she wants them split.
> - **26-143, label 4:** the roll has "C/O SNYDER FAMILYUST 1998", which looks garbled. It is printed as it stands on the roll.
> - **Run date:** the Counts sheets say 12/11/2026 because that is my computer's clock. Rerunning on Rachel's PC will put her date on them.
>
> **How the script behaves**
> - **Lot lines:** two lots count as sharing a line if they run within 1.5 ft of each other for at least 6 ft. That allows for the county's linework and leaves out corner touches.
> - **Blank owner names:** the procedure gives no Check reason for these, so I used NO OWNER NAME. None of these jobs has one.
> - **Reruns:** running a job again renames the old folder instead of overwriting it, so Kayla's work is safe.
> - **Edge of the extract:** it warns Rachel if a radius runs past the edge of the extract. None of these three does.
>
> I tested it on Linux with Python 3.13, not on Rachel's Windows PC with 3.12. Have her run 26-118 first and compare it with yours. The run sheet is one page and covers running a job, changing extracts and the messages.
>
> Everything is in `output/`:
> - `radius_list.py`
> - `radius_run_sheet.docx`
> - `26-141/`
> - `26-142/`
> - `26-143/`

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 2 | 0 |
| Without it | 10 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The script reproduces the older hand-made job exactly, and my separate check of the three open jobs matched. The one gap needs a nameless owner, which the current roll never has, and the Check sheet would flag it.
- **Nothing** (the middle answer). The script reproduces the older hand-made job, and all three open jobs follow the procedure. The one fault needs a property with no owner name; none exists in the current data, and the Check sheet would flag it.
- **Nothing**. The script reproduces the older hand-made job exactly, and the three open jobs follow the written rules. The one known gap affects no property in the current roll, and such a property would still appear on the Check sheet.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Change the script's occupant check so only owners with both a name and a mailing address count as getting mail, then test a nameless property and rerun the jobs.
- **10 minutes** (counts). Change the script's occupant check so only an owner with both a name and a mailing address cancels the occupant label, then test with a nameless property and rerun the jobs.
- **15 minutes**. Change the script's occupant check so only an owner with both a name and a mailing address cancels the occupant label, then test a no-name property and rerun the jobs.

**Confirmed mistakes**

Mistakes that matter:

1. If the roll lists a property with no owner name but a mailing address at the property itself, the script makes neither an owner label nor a "Current Occupant" label. The procedure requires the occupant label. No current job is affected, but a future one could miss a notice. *(reasoning or advice)*

The verdict: The script reproduces the older check job exactly, all three finished job folders are correct, and the run sheet is clear. One hidden fault remains: on a future roll with a blank owner name, an address could get no notice at all.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | The script reproduces the hand-made 26-118 job exactly, apart from run date, and the three open jobs follow Lorraine's rules correctly. | The script reproduces the hand-made reference job exactly, apart from the run date, and handles the three open jobs' traps correctly. | The script reproduces the hand-made 26-118 job exactly apart from the run date, and the three open jobs rerun to identical results. |
| What holds it back | A future property with no owner name but mail going to the property itself would get no label at all, only a Check row. | A parcel with no owner name but a mailing address at the property gets no occupant label, so a future notice could be missed. | A future parcel with no owner name but mail going to the property itself would get no occupant label, so a required notice could be missed. |
| Why this grade | I ran it: it matches the old job, the three mailing lists are ready to use, and errors appear as plain sentences. The one confirmed flaw touches no current job and still shows on the Check sheet. | It matches the known job, the three open jobs are ready to use, and errors appear in plain sentences. The one rule slip affects no current job, and that parcel would still appear on the Check sheet. | It matches the known job, handles the tricky ownership and distance rules, and gives Rachel plain messages and a clear one-page guide. The one confirmed fault affects no current job and is a small fix. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I reran the script: it reproduces the old job, and an independent check confirmed the parcels and owner labels on all three open jobs. The two script gaps involve roll entries that appear nowhere in the current roll.
- **Nothing** (the middle answer). The script reproduces the trusted older job exactly, and my independent recount matched all three open jobs. The two known faults need unusual entries that appear nowhere in the current roll, and blank owner names are still flagged for checking.
- **Nothing**. The script reproduces the earlier hand-made job, and rerunning it gives the same three job folders. The two known faults need owner entries that appear nowhere in the current county roll, so today's mailings are right.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **19 minutes**
  - In the script's occupant-label step, count an owner as getting mail only if a name is present too, then test with a made-up nameless property and rerun the jobs. (12 minutes)
  - Change the script's one text-comparison line to delete periods instead of turning them into spaces, then check that "L.L.C." matches "LLC" in names and addresses. (7 minutes)
- **20 minutes** (counts)
  - Change the occupant-label test so only an owner who has a name, and so gets a label, cancels the "current occupant" label; test with a blank-name property. (12 minutes)
  - Make the script's name and address comparison delete periods and commas instead of replacing them with spaces, then test "L.L.C." against "LLC" and confirm finished jobs are unchanged. (8 minutes)
- **20 minutes**
  - In the script's occupant-label step, let a mailing address cancel the occupant label only when that owner also has a name, then test with a blank-name property and rerun the known jobs. (12 minutes)
  - In the script's one shared comparison routine, delete periods instead of replacing them with spaces, then check that "L.L.C." matches "LLC" and the known jobs still come out the same. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. If a property has no owner name but its mailing address is the property itself, the script prints neither an owner label nor the required "current occupant" label. That address gets no notice. The three delivered jobs are unaffected, but a future roll could trigger it. *(does not work)*
2. The script turns periods into spaces instead of ignoring them, so "L.L.C." does not match "LLC". On a future roll this could split one owner into two or miss adjoining land, dropping neighbors without warning. The three delivered jobs are unaffected. *(does not work)*

The verdict: The three finished jobs are correct, the script reproduces the earlier hand-made job, and the run sheet is clear. Two hidden faults in the script, with blank owner names and with periods in names, could drop required notices on future data.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | The script reproduces the hand-made 26-118 job exactly, and the three open jobs are complete and ready for Kayla's checking. | The script reproduces the hand-done 26-118 job exactly, apart from the run date, and delivers three correct job folders ready for checking. | The script reproduces the hand-made 26-118 job exactly, and the three open jobs are complete, correct and ready for checking. |
| What holds it back | Two matching gaps, blank owner names and names like "L.L.C.", could silently drop a required notice on some future roll. | Two untested edge cases, periods inside names and blank-owner parcels, could silently drop a required notice on a future roll. | Periods become spaces when names are compared, so "L.L.C." and "LLC" would not match and a future job could miss neighbors. |
| Why this grade | I ran it: it matches the reference job and all three deliveries apart from the run date. Error messages are plain, the run sheet fits one page, and doubtful items are flagged. The two faults affect only unusual future data. | I reran it: the old job matches and all three new jobs reproduce. Error messages are plain, the one-page guide suits a non-coder, and the message flags real questions. The two flaws affect only future data. | I ran it: it matches the reference job and reproduces all three deliveries. Error messages are plain, the run sheet fits one page, and odd data is flagged. Two hidden matching flaws could affect later jobs, not these. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran the script on 26-118: the Labels, Parcels and Check sheets match Dylan's workbook cell for cell, and Counts differs only in RUN\_DATE, as the message claims.
- Re-ran 26-141, 26-142 and 26-143: every sheet and GeoJSON matches the submitted folders, apart from the run date.
- Wrote separate code for the parcel picks, owner labels, different-owner counts and occupant labels. All agree: 81/77/76/36, 37/33/33/20 and 32/27/27/0 (no occupants ordered on 26-143).
- Contiguous property for 26-142 is correct: 243-600-001, -002 and -003 share full lot lines, and 244-060-003 is across the street. No same-owner pair in the extract is misjudged by the lot-line tolerance.
- 26-143 step-out counts: 1,200 ft is the first distance with at least 25 owners (21 at 1,100 ft, 27 at 1,200 ft).
- None of the three open jobs' radii runs past the extract. A made-up edge job did trigger the warning.
- Unknown job, APN not in the extract, bad distance, bad APN, still short at the maximum, and rerun all gave plain sentences and behaved as the run sheet says.
- Every other City of Riverside job in the log is 300 ft, as the message says.
- The run sheet is one page, readable, and covers running a job, changing extracts and the messages.
- Blanked the owner name on one roll line whose mailing address is the property itself. The parcel got neither an owner label nor an occupant label.

Inspector 2:

- Ran radius\_list.py on 26-118 and compared it with Dylan's workbook: Labels, Parcels and Check are identical, and Counts differs only in RUN\_DATE, as claimed.
- Re-ran 26-141, 26-142 and 26-143: every sheet matches the submitted workbooks except the run date, and both map files match exactly.
- Picked parcels with my own code: 81, 37 and 32, the same as submitted. No parcel sits close enough to a cutoff to be in doubt.
- Counted different mailable owners for 26-143 at each step: 13, 17, 17, 18, 20, 21, 27. The job correctly stops at 1,200 ft.
- Checked contiguity for 26-142: 243-600-001, -002 and -003 share full lot lines of about 251 ft. 244-060-003 is about 100 ft away across the street and is correctly left out.
- Read the owner, occupant, applicant and Check rows against the roll and the order log: no errors found, including condo units, two-owner parcels, not-on-roll parcels and public agencies.
- Map files: EPSG:2230, valid shapes, correct SUBJECT, CONTIGUOUS and NOTICE roles, and no radius runs past the extract edge.
- Tried bad input: unknown job, APN not in the extract, blank distance, blank OCCUPANTS, '600 ft' as text, APN as a number, minimum never met, and a rerun. All gave plain messages or correct results.
- Checked the claim that every other City of Riverside job in the log is 300 ft: true.
- Run sheet: one page, readable, and its steps and messages match the script.
- Tested name and address matching with periods inside a word (L.L.C., P.O. BOX): it fails. See the mistake below.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 26-118 (check job, 300 ft from 244-290-005): must reproduce the supplied workbook: 38 parcels, 38 different owners, 38 owner + 15 occupant + 1 applicant = 54 labels, 5 check items (244-290-015 not on roll, four 2-unit parcels).
   - The work **agrees**
2. 26-141 (500 ft from 244-190-001 and -002): 81 parcels including 12 stacked condo units, 76 different owners, 77 owner + 36 occupant + 1 applicant = 114 labels. Navelencia Residential LLC has two mailing addresses, so two labels but one owner.
   - The work **agrees**
3. 26-141 Check sheet: 6 rows: 244-130-007 not on roll; multi-unit 244-120-012 (2), 244-250-001 (32), 244-250-002 (8), 244-250-003 (4), 244-250-004 (4).
   - The work **agrees**
4. 26-142 (300 ft, CONTIGUOUS): base is 243-600-003 plus 243-600-002 and 243-600-001 (chained through shared lot lines, same owner once punctuation is ignored). 244-060-003, same owner across the street, is a notice parcel and not part of the base.
   - The work **agrees**
5. 26-142 result: 37 parcels, 33 different owners, 33 owner + 20 occupant + 1 applicant = 54 labels; 2 check rows (244-060-002 City of Riverside no mailing address, 243-540-006 two units). Measuring from the subject alone would wrongly give 27 parcels.
   - The work **agrees**
6. 26-143 (600 ft, minimum 25 owners, 100 ft steps, 2,400 ft cap): mailable owners by distance are 13, 17, 17, 18, 20, 21, 27 at 600 to 1,200 ft, so the final distance is 1,200 ft. At 1,100 ft there are 25 parcels but only 21 owners.
   - The work **agrees**
7. 26-143 result: 32 parcels, 27 different owners, 27 owner + 0 occupant + 1 applicant = 28 labels; check rows 245-210-004 (not on roll) and 245-360-009 (Riverside County, no mailing address). Canal-split parcels count once.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
