# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## data\_dictionary.pdf

[Open the file](output/data_dictionary.pdf) · PDF, 137 KB

```
--- page 1 of 14 ---
Lake sturgeon genotype database: data dictionary
1
Lake sturgeon genotype database: data dictionary
For anyone loading or querying sturgeon.sqlite. The same structure, empty, is built by schema.sql. Next page: the tables
on one diagram. After that, each table and view in turn, then loading steps and starter queries.
Before you write to it
Run PRAGMA foreign_keys = ON; every time you connect. SQLite leaves foreign keys off by default, on every connection,
and without it the database will accept a tube or a run that points at nothing. Reading does not need it. SQLite must be
version 3.25 or later.
Conventions
• Dates are text, YYYY-MM-DD. They sort and compare correctly as they are.
• Lengths are in mm, weights in kg, allele and fragment sizes in bp, peak heights in RFU.
• Empty means NULL. The loader should never store an empty string.
• Alleles, sizes and heights in allele_call are as GeneMapper exported them. Corrected sizes exist only in the views,
named allele_a and allele_b.
• Capture number, current tag, tube status, usable calls and fish genotypes are all worked out by the views. Nothing needs
updating when a recapture, rerun or re-extraction is loaded: add the rows and the views follow.
• POS-01 and NTC are in the database as controls. No view counts them as tubes or fish.
What is in it
Table
Holds
Rows
Table or view
Holds
Rows
fish
Fish
241
bin_set
Bin sets
2
pit_tag
Tag numbers, old and current
220
locus_bin
Size corrections
24
capture
Fish caught on a date
283
site
Sites
8
sample
Tubes of tissue
295
site_alias
Site spellings
30
control
Plate controls
2
project
Projects
3
dna_plate
DNA plates
7
staff
Staff
7
dna_well
Filled wells: extractions and
controls
310
v_sample_status
One row per tube
295
genotyping_run
Runs
30
v_fish_history
One row per capture
283
run_sample
.fsa files
1,034
v_fish_genotype
One row per fish and locus with
at least one usable call
2,595
allele_call
Calls as exported
4,136
v_genepop
One row per fish with a genotype
at 10 or more loci
216
multiplex
Multiplexes
3
v_call
One row per call
4,136
locus
Loci
12
Row counts are for the 2024 to 2026 files as first loaded, through CCG-26-0096 and run R26-06.

--- page 2 of 14 ---
Lake sturgeon genotype database: data dictionary
2
Diagram of the tables
pit_tag
pit_tag
PK
fish_id
FK
fish
fish_id
PK
site_alias
alias
PK
site_code
FK
site
site_code
PK
site_name
water
latitude
longitude
capture
capture_id
PK
fish_id
FK
capture_date
site_code
FK
pit_tag
FK
old_pit_tag
FK
total_length_mm
weight_kg
sex
project
project_id
PK
title
client
start_date
end_date
sample
lab_id
PK
capture_id
FK
field_id
project_id
FK
tissue
preservative
date_received
received_by
FK
freezer_box
box_position
pit_as_logged
old_pit_as_logged
comments
staff
initials
PK
full_name
role
control
control_id
PK
control_type
description
dna_well
dna_plate
PK FK
well
PK
lab_id
FK
control_id
FK
kit
dna_ng_per_ul
a260_a280
elution_ul
comments
dna_plate
dna_plate
PK
extraction_date
extracted_by
FK
run_sample
run_id
PK FK
well
PK FK
dna_plate
FK
sample_name
sample_file
genotyping_run
run_id
PK
run_date
dna_plate
FK
multiplex
FK
instrument
polymer
bin_set
FK
operator
FK
purpose
multiplex
multiplex
PK
panel_name
bin_set
bin_set
PK
is_reporting
comments
allele_call
run_id
PK FK
well
PK FK
locus
PK FK
allele_1
allele_2
size_1
size_2
height_1
height_2
locus
locus
PK
locus_label
panel_order
multiplex
FK
dye
repeat_bp
locus_bin
bin_set
PK FK
locus
PK FK
add_to_get_v2
min_size_bp
max_size_bp
comments
How to read it
Fish, captures and tubes
DNA plates, runs and calls
Reference lists
many rows (fork) to one row (bar)
PK  primary key, in bold. Two or three bold columns
       make up the key together.
FK  must match a row in the table the line goes to.
Follow the middle row left to right to take a fish
from capture to tube to DNA well to file to call.

--- page 3 of 14 ---
Lake sturgeon genotype database: data dictionary
3
Tables
“Filled?” says whether SQLite insists on a value. PK is the primary key; where several columns say PK, they form the key
together. FK names the table the value must already exist in.
Fish, captures and tubes
fish
One row per fish. The ID is all there is; everything else about a fish is a capture, a tag or a tube.
Column
Type
Filled?
Key
Unit
Meaning
fish_id
TEXT
always
PK
Our ID for the fish: LS- and four digits. Numbered in
order of first capture for the fish loaded so far; the
number carries no meaning.
Checks and notes
• Any fish with a tag has its numbers in pit_tag. An untagged fish has one capture and no tag row.
pit_tag
Every PIT number a fish has carried, old or current, so a fish can be found by either one.
Column
Type
Filled?
Key
Unit
Meaning
pit_tag
TEXT
always
PK
Tag number, cleaned: no dots, spaces or hyphens,
letters in capitals. Either 15 digits or 10 characters
0–9 and A–F. Anything else is refused.
fish_id
TEXT
always
FK to fish
The fish that carries or carried this tag.
Checks and notes
• A tag belongs to one fish.
• There is no “current” flag to maintain. v_fish_history works out the current tag from the captures.
capture
One row per fish per date. Length, weight and sex belong here, not to the tube.
Column
Type
Filled?
Key
Unit
Meaning
capture_id
INTEGER
always
PK
Row number given by SQLite. Used only to join to
sample.
fish_id
TEXT
always
FK to fish
The fish caught.
capture_date
TEXT
always
date
Date collected, YYYY-MM-DD.
site_code
TEXT
always
FK to site
Where it was caught.
pit_tag
TEXT
optional
FK to pit_tag
Tag the fish left with. Empty if it was too small to
tag.
old_pit_tag
TEXT
optional
FK to pit_tag
Old PIT from the sample log: a tag this one replaced,
or a second tag found in the fish.
total_length_mm
INTEGER
optional
mm
Total length. The 2024 log was in cm and has been
multiplied by 10.
weight_kg
REAL
optional
kg
Weight.
sex
TEXT
always
F, M or U (unknown) as judged at this capture. “?”
and blank were loaded as U.

--- page 4 of 14 ---
Lake sturgeon genotype database: data dictionary
4
Checks and notes
• One capture per fish per date.
• pit_tag and old_pit_tag must both belong to this fish.
• weight_kg / (length in m)³ must be between 1 and 30. This is there to catch a length in cm or a weight in g; the fish
loaded so far run from 3.9 to 7.3.
sample
One row per tube of tissue.
Column
Type
Filled?
Key
Unit
Meaning
lab_id
TEXT
always
PK
Lab ID on the tube, CCG-yy-nnnn.
capture_id
INTEGER
always
FK to capture
The capture the tissue came from. Two tubes taken
the same day share one capture.
field_id
TEXT
always
unique
Field number from the crew. A second tube has B
on the end.
project_id
TEXT
always
FK to project
Project the tube belongs to.
tissue
TEXT
always
“fin clip” or “barbel”. The log’s fin, fin clip and FC are
all fin clip; barbel and BB are barbel.
preservative
TEXT
optional
As logged: EtOH in 2024, 95% EtOH since.
date_received
TEXT
always
date
Date the tube reached the lab, YYYY-MM-DD.
received_by
TEXT
always
FK to staff
Initials of whoever received it.
freezer_box
TEXT
always
Tissue freezer box, e.g. TIS-24-1.
box_position
TEXT
always
Position in the box, row letter and column number,
e.g. A1.
pit_as_logged
TEXT
optional
PIT exactly as typed in the sample log. Kept for
checking; search on pit_tag instead.
old_pit_as_logged
TEXT
optional
Old PIT exactly as typed.
comments
TEXT
optional
Comments or Notes column of the sample log.
Checks and notes
• A freezer position holds one tube.
• date_received cannot be before the capture date. Like the other date checks, this runs when the tube is written, so
correcting a capture date later does not trigger it.
DNA plates, runs and calls
dna_plate
One row per DNA extraction plate.
Column
Type
Filled?
Key
Unit
Meaning
dna_plate
TEXT
always
PK
Plate name, Eyy-nn.
extraction_date
TEXT
always
date
Date of extraction, YYYY-MM-DD.
extracted_by
TEXT
always
FK to staff
Initials of the tech.

--- page 5 of 14 ---
Lake sturgeon genotype database: data dictionary
5
dna_well
One row per filled well on a DNA plate: one extraction of one tube, or one control. A re-extraction is another row for the
same tube on a later plate.
Column
Type
Filled?
Key
Unit
Meaning
dna_plate
TEXT
always
PK
FK to dna_plate
The plate.
well
TEXT
always
PK
Well on the DNA plate, A01 to H12.
lab_id
TEXT
optional
FK to sample
The tube extracted. Empty for a control.
control_id
TEXT
optional
FK to control
The control. Empty for a tube.
kit
TEXT
optional
Extraction kit. Empty for POS-01, which is not
extracted here.
dna_ng_per_ul
REAL
optional
ng/µL
DNA concentration.
a260_a280
REAL
optional
ratio
A260/A280 absorbance ratio. Empty for NTC.
elution_ul
REAL
optional
µL
Elution volume.
comments
TEXT
optional
Notes column of the extraction log, including
“re-extraction”.
Checks and notes
• Each well holds a tube or a control, never both and never neither.
• A plate cannot be dated before its tubes were received.
control
The plate controls. They are kept apart from sample so they can never be counted as tubes or fish.
Column
Type
Filled?
Key
Unit
Meaning
control_id
TEXT
always
PK
POS-01 or NTC, as written in the extraction log and
the exports.
control_type
TEXT
always
“positive” or “negative”.
description
TEXT
optional
What the control is.
genotyping_run
One row per run: one multiplex on one DNA plate.
Column
Type
Filled?
Key
Unit
Meaning
run_id
TEXT
always
PK
Run name, Ryy-nn.
run_date
TEXT
always
date
Date of the run, YYYY-MM-DD.
dna_plate
TEXT
always
FK to dna_plate
DNA plate that was run.
multiplex
TEXT
always
FK to multiplex
MP1, MP2 or MP3.
instrument
TEXT
optional
Genetic analyzer model.
polymer
TEXT
optional
Polymer used.
bin_set
TEXT
always
FK to bin_set
Bin set the run was called with. This decides the size
correction.
operator
TEXT
always
FK to staff
Initials of the operator.
purpose
TEXT
optional
As written in the run list: first pass or rerun.
Checks and notes
• run_date cannot be before the extraction date.
• The bin set must already have a correction in locus_bin for every locus in the multiplex.

--- page 6 of 14 ---
Lake sturgeon genotype database: data dictionary
6
run_sample
One row per .fsa file: one DNA well on one run. Running the same DNA again adds a row under the new run.
Column
Type
Filled?
Key
Unit
Meaning
run_id
TEXT
always
PK
FK to genotyping_run
The run.
well
TEXT
always
PK
FK to dna_well
Well on the DNA plate, from the Sample File name.
dna_plate
TEXT
always
FK to dna_well
The run’s DNA plate. Repeated here so the keys can
check the well against it.
sample_name
TEXT
always
Sample Name as exported. _rr marks a rerun of the
same DNA. Controls are exported without it.
sample_file
TEXT
always
unique
Sample File as exported. Unique, so a file cannot be
loaded twice.
Checks and notes
• The well must exist on the DNA plate listed for the run.
• sample_name must be the tube or control the extraction log has in that well, with or without _rr on the end.
• sample_file must equal run_id_well_sample_name.fsa.
allele_call
One row per file and locus, exactly as GeneMapper exported it. Nothing here is corrected for bins. For corrected alleles use
v_call.
Column
Type
Filled?
Key
Unit
Meaning
run_id
TEXT
always
PK
FK to run_sample
The run.
well
TEXT
always
PK
FK to run_sample
Well on the DNA plate.
locus
TEXT
always
PK
FK to locus
Locus, by its GeneMapper marker name.
allele_1
TEXT
optional
bp
Allele 1: a whole number, or OB for a peak outside
the bins. Empty if the locus failed. Text, because of
OB.
allele_2
TEXT
optional
bp
Allele 2, same form. For a homozygote the 2024
export repeats allele 1 here; from 2025 on it is
empty.
size_1
REAL
optional
bp
Measured fragment size for allele 1, two decimals in
the export.
size_2
REAL
optional
bp
Measured fragment size for allele 2.
height_1
INTEGER
optional
RFU
Peak height for allele 1.
height_2
INTEGER
optional
RFU
Peak height for allele 2.
Checks and notes
• The locus must be in the run’s multiplex.
• Each allele has a size and a height, or all three are empty.
• A failed locus has a row with no alleles.

--- page 7 of 14 ---
Lake sturgeon genotype database: data dictionary
7
Reference lists
multiplex
The three PCR multiplexes.
Column
Type
Filled?
Key
Unit
Meaning
multiplex
TEXT
always
PK
MP1, MP2 or MP3.
panel_name
TEXT
always
unique
Panel name in the GeneMapper export, e.g.
LS12_MP1.
locus
The 12 microsatellite loci.
Column
Type
Filled?
Key
Unit
Meaning
locus
TEXT
always
PK
GeneMapper marker name, e.g. Afu68b. This is the
name used throughout the database.
locus_label
TEXT
always
unique
Name with a space, for reports, e.g. Afu 68b.
panel_order
INTEGER
always
unique
Position in the panel, 1 to 12.
multiplex
TEXT
always
FK to multiplex
Multiplex the locus is in.
dye
TEXT
always
Dye channel: B, G, Y or R.
repeat_bp
INTEGER
always
bp
Repeat length.
bin_set
The GeneMapper bin sets. A new one is a new row, not a new column.
Column
Type
Filled?
Key
Unit
Meaning
bin_set
TEXT
always
PK
v1, v2, and v3 when it comes.
is_reporting
INTEGER
always
0 or 1
1 for the bin set that results are reported in. Now
v2.
comments
TEXT
optional
When and why.
Checks and notes
• At most one bin set can be the reporting one, and only once it has a correction for every locus.
locus_bin
The size correction for each locus in each bin set.
Column
Type
Filled?
Key
Unit
Meaning
bin_set
TEXT
always
PK
FK to bin_set
The bin set.
locus
TEXT
always
PK
FK to locus
The locus.
add_to_get_v2
INTEGER
always
bp
What to add to a call made in this bin set to get the
v2 size. 0 if the locus did not move. Always relative
to v2, whichever set is being reported.
min_size_bp
INTEGER
optional
bp
Smallest expected allele in this bin set. Given for v2
only.
max_size_bp
INTEGER
optional
bp
Largest expected allele in this bin set. Given for v2
only.
comments
TEXT
optional
Remarks from the Loci sheet.

--- page 8 of 14 ---
Lake sturgeon genotype database: data dictionary
8
Checks and notes
• A row cannot be deleted while any run uses its bin set.
site
The sampling reefs and bays.
Column
Type
Filled?
Key
Unit
Meaning
site_code
TEXT
always
PK
Three-letter code.
site_name
TEXT
always
unique
Full name.
water
TEXT
always
River or lake.
latitude
REAL
optional
degrees
Decimal degrees north.
longitude
REAL
optional
degrees
Decimal degrees east; negative here because the
sites are west.
site_alias
Every spelling of a site that the logs have used, plus its code and full name. One lookup turns any of them into a site code.
Capitals do not matter.
Column
Type
Filled?
Key
Unit
Meaning
alias
TEXT
always
PK
Spelling.
site_code
TEXT
always
FK to site
The site it means.
project
Client projects.
Column
Type
Filled?
Key
Unit
Meaning
project_id
TEXT
always
PK
Project number, P-nnnn.
title
TEXT
always
Project title.
client
TEXT
always
Client name.
start_date
TEXT
always
date
Start, YYYY-MM-DD.
end_date
TEXT
optional
date
End, YYYY-MM-DD. Empty while the project is
open.
staff
People whose initials appear in the logs.
Column
Type
Filled?
Key
Unit
Meaning
initials
TEXT
always
PK
Initials as used in the logs.
full_name
TEXT
always
Name.
role
TEXT
optional
Job.

--- page 9 of 14 ---
Lake sturgeon genotype database: data dictionary
9
Views
v_sample_status
One row per tube. How far each tube has got. Controls are not in it.
• received: not on any DNA plate.
• extracted: on a DNA plate, nothing run.
• incomplete: run, with usable calls at fewer than 10 of the 12 loci.
• complete: usable calls at 10 or more loci.
• Calls from all of the tube’s extractions and runs count together. A locus called twice still counts once.
Column
Type
Unit
Meaning
lab_id
TEXT
The tube.
project_id
TEXT
Its project.
fish_id
TEXT
The fish it came from.
site_code
TEXT
Capture site, code.
site_name
TEXT
Capture site, full name.
date_collected
TEXT
date
Capture date.
date_received
TEXT
date
Date the tube reached the lab.
latest_dna_plate
TEXT
Most recent DNA plate the tube is on. Empty if not extracted.
latest_plate_date
TEXT
date
Extraction date of that plate.
usable_loci
INTEGER
loci
Number of the 12 loci with at least one usable call.
status
TEXT
received, extracted, incomplete or complete.
v_fish_history
One row per capture. Each fish’s captures in date order, with growth.
• The current tag is the tag from the latest capture, leaving out any number that has been logged as an old tag. It is the
same on every row for the fish.
Column
Type
Unit
Meaning
fish_id
TEXT
The fish.
current_pit_tag
TEXT
The tag it carries now. Empty for untagged fish.
capture_number
INTEGER
1 for the first capture, then 2, 3 and so on.
capture_date
TEXT
date
Date caught.
site_code
TEXT
Site, code.
site_name
TEXT
Site, full name.
total_length_mm
INTEGER
mm
Length at this capture.
weight_kg
REAL
kg
Weight at this capture.
sex
TEXT
Sex as judged at this capture: F, M or U. It can differ from one capture to the
next.
days_since_previous
INTEGER
days
Days since the capture before. Empty for the first.
growth_mm
INTEGER
mm
Change in length since the capture before. Empty for the first.

--- page 10 of 14 ---
Lake sturgeon genotype database: data dictionary
10
v_fish_genotype
One row per fish and locus with at least one usable call. The agreed genotype for each fish, from every usable call on every
tube of that fish, in v2 sizes.
• ok: more than half of the usable calls are the same genotype.
• conflict: no genotype has more than half, so a 1–1 split is a conflict. The alleles are left empty until a rerun settles it.
• A locus with no usable call has no row.
Column
Type
Unit
Meaning
fish_id
TEXT
The fish.
locus
TEXT
The locus.
panel_order
INTEGER
Position in the panel, 1 to 12.
allele_a
INTEGER
bp
Smaller allele, v2 size. Empty for a conflict.
allele_b
INTEGER
bp
Larger allele, v2 size. Equal to allele_a for a homozygote. Empty for a
conflict.
usable_calls
INTEGER
calls
Number of usable calls.
agreeing_calls
INTEGER
calls
How many of them have the most common genotype.
genotype_status
TEXT
ok or conflict.
v_genepop
One row per fish with a genotype at 10 or more loci. Genotypes in Genepop coding, one column per locus in panel order.
• Six digits per locus: three for the smaller allele, three for the larger. 162166 is 162/166.
• 000000 where the fish has no genotype at that locus, whether from no usable call or a conflict.
• The locus columns are fixed in the view. Moving to a different panel means rewriting this view, not the tables.
Column
Type
Unit
Meaning
population
TEXT
Site code of the fish’s first capture.
fish_id
TEXT
The fish.
afu68,
afu68b,
acig35,
acig110
TEXT
bp, 2 × 3
digits
MP1 loci, panel order 1 to 4.
afug9,
afug56,
afug63,
afug74
TEXT
bp, 2 × 3
digits
MP2 loci, panel order 5 to 8.
afug112,
afug160,
afug195,
spl120
TEXT
bp, 2 × 3
digits
MP3 loci, panel order 9 to 12.

--- page 11 of 14 ---
Lake sturgeon genotype database: data dictionary
11
v_call
One row per call. A helper the other views are built on. It ties each raw call to its tube and fish, corrects the sizes and
decides whether the call is usable. Use it to see why a locus came out the way it did.
• usable: alleles present, neither is OB, every called peak at least 150 RFU.
• Controls are included, with lab_id and fish_id empty. Filter on lab_id IS NOT NULL to leave them out.
Column
Type
Unit
Meaning
run_id
TEXT
The run.
run_date
TEXT
date
Date of the run.
dna_plate
TEXT
DNA plate that was run.
well
TEXT
Well on the DNA plate.
sample_file
TEXT
The .fsa file.
lab_id
TEXT
The tube. Empty for a control.
control_id
TEXT
The control. Empty for a tube.
fish_id
TEXT
The fish. Empty for a control.
locus
TEXT
The locus.
panel_order
INTEGER
Position in the panel, 1 to 12.
bin_set
TEXT
Bin set the run was called with.
allele_1,
allele_2
TEXT
bp
As exported.
size_1,
size_2
REAL
bp
As exported.
height_1,
height_2
INTEGER
RFU
As exported.
allele_a,
allele_b
INTEGER
bp
Corrected to v2, smaller first. A homozygote has the same value in both.
Empty if the locus failed or either allele is OB. Filled in for low peaks too, so
check is_usable.
call_result
TEXT
usable, failed (no alleles), OB (not looked at yet) or low peak (under 150
RFU).
is_usable
INTEGER
0 or 1
1 if call_result is usable.

--- page 12 of 14 ---
Lake sturgeon genotype database: data dictionary
12
Loading new data
Names starting with a colon are values the loader supplies. Anything that breaks a rule stops with an error and nothing is
stored, as long as the load is inside one transaction. Roll back, fix the source, load again.
A new run
The DNA plate and its wells must be in first (dna_plate, then dna_well), and the run list supplies the plate, multiplex and
bin set. Reruns are loaded the same way as first runs.
Export column
Goes to
How
Sample File
run_sample.run_id, well, sample_file
Split at the first two underscores: run, well, then the sample
name.
Sample Name
run_sample.sample_name
Keep _rr. The tube is found through the well, not the name.
Panel, Dye
not stored
Compare with multiplex.panel_name and locus.dye, and stop
if they differ.
Marker
allele_call.locus
Allele 1, Allele 2
allele_call.allele_1, allele_2
Text, as exported. Do not fill in a blank Allele 2 or correct for
bins.
Size 1, Size 2
allele_call.size_1, size_2
Number.
Height 1, Height 2
allele_call.height_1, height_2
Whole number.
PRAGMA foreign_keys = ON;
BEGIN;
INSERT INTO genotyping_run (run_id, run_date, dna_plate, multiplex,
       instrument, polymer, bin_set, operator, purpose)
VALUES (:run, :run_date, :dna_plate, :multiplex,
       :instrument, :polymer, :bin_set, :operator, :purpose);
-- once per Sample File
INSERT INTO run_sample (run_id, well, dna_plate, sample_name, sample_file)
VALUES (:run, :well, :dna_plate, :sample_name, :sample_file);
-- once per line of the export, failed loci included
INSERT INTO allele_call (run_id, well, locus, allele_1, allele_2,
       size_1, size_2, height_1, height_2)
VALUES (:run, :well, :marker, :allele_1, :allele_2,
       :size_1, :size_2, :height_1, :height_2);
COMMIT;
Turn blanks into NULL. Keep the lines for failed loci. The exports have Windows line endings and tabs. When an OB peak
has been looked at and the plate re-exported, update that row in allele_call with the new values.
New tubes, including recaptures
1. Clean the tag. “none” and blank are NULL. For the rest:
SELECT upper(replace(replace(replace(:raw, '.', ''), ' ', ''), '-', ''));
2. Look for the fish by the tag and by the old tag, if there is one:
SELECT DISTINCT fish_id FROM pit_tag
WHERE pit_tag IN (:pit, :old_pit);
One row: use that fish. No row: it is a new fish, so take the next number below. Two rows: one fish was entered as two, so
merge them first (next section). A fish without a tag is always new.
SELECT printf('LS-%04d',
       COALESCE(max(CAST(substr(fish_id, 4) AS INTEGER)), 0) + 1)
FROM fish;

--- page 13 of 14 ---
Lake sturgeon genotype database: data dictionary
13
3. Add what is missing, in this order:
INSERT INTO fish (fish_id) VALUES (:fish);   -- new fish only
-- one row for each tag on the log row: :pit, then :old_pit if there is one
INSERT INTO pit_tag (pit_tag, fish_id) VALUES (:tag, :fish)
ON CONFLICT (pit_tag) DO NOTHING;
INSERT INTO capture (fish_id, capture_date, site_code, pit_tag, old_pit_tag,
       total_length_mm, weight_kg, sex)
VALUES (:fish, :date, (SELECT site_code FROM site_alias WHERE alias = :site),
       :pit, :old_pit, :length_mm, :weight_kg, :sex)
ON CONFLICT (fish_id, capture_date) DO NOTHING;   -- second tube, same day
INSERT INTO sample (lab_id, capture_id, field_id, project_id, tissue,
       preservative, date_received, received_by, freezer_box, box_position,
       pit_as_logged, old_pit_as_logged, comments)
SELECT :lab_id, capture_id, :field_id, :project, :tissue,
       :preservative, :received, :received_by, :box, :position,
       :pit_raw, :old_pit_raw, :comments
FROM capture WHERE fish_id = :fish AND capture_date = :date;
If the capture is already there, the second tube joins it and the length, weight and sex already stored are kept. Have the
loader compare them and stop if the new row disagrees.
Two fish that turn out to be one
This happens when a fish is retagged and the old number only turns up later. Move the tags and the captures follow. Here
LS-0240 becomes part of LS-0012. Foreign keys must be on, or the captures will be left behind.
UPDATE pit_tag SET fish_id = 'LS-0012' WHERE fish_id = 'LS-0240';
DELETE FROM fish WHERE fish_id = 'LS-0240';
A new bin set
Watch the sign. The database stores what to add to a v3 call to get v2. If the new Loci sheet says “add 2 to a v2 call to get
v3”, that is −2 here. Example, with only Afu68b moving:
BEGIN;
INSERT INTO bin_set (bin_set, comments) VALUES ('v3', 'Bins re-anchored ...');
-- every locus gets a row; 0 where nothing moved
INSERT INTO locus_bin (bin_set, locus, add_to_get_v2)
SELECT 'v3', locus, 0 FROM locus;
UPDATE locus_bin SET add_to_get_v2 = -2
WHERE bin_set = 'v3' AND locus = 'Afu68b';
COMMIT;
Runs called with v3 can now be loaded, and everything still reports in v2. To report in v3 instead:
BEGIN;
UPDATE bin_set SET is_reporting = 0 WHERE is_reporting = 1;
UPDATE bin_set SET is_reporting = 1 WHERE bin_set = 'v3';
COMMIT;
Every view then gives v3 sizes, for old runs as well as new. No table or view changes.

--- page 14 of 14 ---
Lake sturgeon genotype database: data dictionary
14
Queries to start from
Everything about one fish, by any tag it has ever had
SELECT * FROM v_fish_history
WHERE fish_id = (SELECT fish_id FROM pit_tag WHERE pit_tag = '989001074310563');
One fish from capture to call
SELECT c.capture_date, s.lab_id, v.dna_plate, v.well, v.run_id,
       v.locus, v.allele_1, v.allele_2, v.bin_set, v.allele_a, v.allele_b, v.call_result
FROM capture c
JOIN sample s ON s.capture_id = c.capture_id
LEFT JOIN v_call v ON v.lab_id = s.lab_id
WHERE c.fish_id = 'LS-0054'
ORDER BY c.capture_date, s.lab_id, v.panel_order, v.run_date;
Conflicts waiting for a rerun, with the calls behind them
SELECT v.fish_id, v.locus, v.lab_id, v.run_id, v.allele_a, v.allele_b
FROM v_fish_genotype g
JOIN v_call v ON v.fish_id = g.fish_id AND v.locus = g.locus AND v.is_usable = 1
WHERE g.genotype_status = 'conflict'
ORDER BY v.fish_id, v.run_date;
OB peaks nobody has looked at yet
SELECT lab_id, locus, run_id, well, allele_1, allele_2, size_1, size_2
FROM v_call WHERE call_result = 'OB' ORDER BY run_id, well;
Control check: any peak in an NTC
SELECT run_id, locus, allele_1, height_1
FROM v_call WHERE control_id = 'NTC' AND call_result <> 'failed';
Monthly count for a client
SELECT v.project_id, p.client, v.status, count(*) AS tubes
FROM v_sample_status v JOIN project p ON p.project_id = v.project_id
GROUP BY v.project_id, v.status;
```

## schema.sql

[Open the file](output/schema.sql) · SQL code, 23 KB

```
-- Lake sturgeon genotype database
-- Corktown Conservation Genetics, LAB-412
--
-- Builds the whole database empty: tables, indexes, triggers and views.
--     sqlite3 new.sqlite < schema.sql
-- Needs SQLite 3.25 or later (window functions) and nothing else.
--
-- SQLite only enforces foreign keys on connections that ask for it.
-- Every program or shell that writes to this database must first run
--     PRAGMA foreign_keys = ON;
--
-- Column meanings, units and loading steps are in data_dictionary.pdf.

PRAGMA foreign_keys = ON;

BEGIN;

-- Dates are checked with "date(x) IS x": it accepts YYYY-MM-DD for a real day and
-- turns away everything else, including 5/6/24, for which date() returns NULL.

PRAGMA user_version = 1;

-- ---------------------------------------------------------------------
-- Reference tables
-- ---------------------------------------------------------------------

CREATE TABLE staff (
    initials    TEXT NOT NULL PRIMARY KEY,
    full_name   TEXT NOT NULL,
    role        TEXT
);

CREATE TABLE project (
    project_id  TEXT NOT NULL PRIMARY KEY CHECK (project_id GLOB 'P-[0-9][0-9][0-9][0-9]'),
    title       TEXT NOT NULL,
    client      TEXT NOT NULL,
    start_date  TEXT NOT NULL CHECK (date(start_date) IS start_date),
    end_date    TEXT CHECK (date(end_date) IS end_date),
    CHECK (end_date >= start_date)
);

CREATE TABLE site (
    site_code   TEXT NOT NULL PRIMARY KEY CHECK (site_code GLOB '[A-Z][A-Z][A-Z]'),
    site_name   TEXT NOT NULL UNIQUE,
    water       TEXT NOT NULL,
    latitude    REAL CHECK (latitude BETWEEN -90 AND 90),
    longitude   REAL CHECK (longitude BETWEEN -180 AND 180)
);

-- Every spelling that may turn up in a sample log, including the code and
-- the full name, so a loader needs only one lookup.
CREATE TABLE site_alias (
    alias       TEXT NOT NULL PRIMARY KEY COLLATE NOCASE,
    site_code   TEXT NOT NULL REFERENCES site (site_code)
);

CREATE TABLE multiplex (
    multiplex   TEXT NOT NULL PRIMARY KEY,
    panel_name  TEXT NOT NULL UNIQUE
);

CREATE TABLE locus (
    locus       TEXT NOT NULL PRIMARY KEY,
    locus_label TEXT NOT NULL UNIQUE,
    panel_order INTEGER NOT NULL UNIQUE CHECK (panel_order > 0),
    multiplex   TEXT NOT NULL REFERENCES multiplex (multiplex),
    dye         TEXT NOT NULL CHECK (dye IN ('B', 'G', 'Y', 'R')),
    repeat_bp   INTEGER NOT NULL CHECK (repeat_bp > 0)
);

CREATE TABLE bin_set (
    bin_set      TEXT NOT NULL PRIMARY KEY,
    is_reporting INTEGER NOT NULL DEFAULT 0 CHECK (is_reporting IN (0, 1)),
    comments     TEXT
);
-- At most one bin set is the one results are reported in.
CREATE UNIQUE INDEX bin_set_one_reporting ON bin_set (is_reporting) WHERE is_reporting = 1;

-- The correction for each locus in each bin set. v2 is the fixed yardstick:
-- add_to_get_v2 is always "what to add to a call made in this bin set to get
-- the v2 size", whatever bin set results are being reported in.
CREATE TABLE locus_bin (
    bin_set       TEXT NOT NULL REFERENCES bin_set (bin_set),
    locus         TEXT NOT NULL REFERENCES locus (locus),
    add_to_get_v2 INTEGER NOT NULL CHECK (typeof(add_to_get_v2) = 'integer'),
    min_size_bp   INTEGER,
    max_size_bp   INTEGER,
    comments      TEXT,
    PRIMARY KEY (bin_set, locus),
    CHECK (max_size_bp >= min_size_bp),
    CHECK (bin_set <> 'v2' OR add_to_get_v2 = 0)
);

-- ---------------------------------------------------------------------
-- Fish, captures and tubes
-- ---------------------------------------------------------------------

CREATE TABLE fish (
    fish_id     TEXT NOT NULL PRIMARY KEY CHECK (fish_id GLOB 'LS-[0-9][0-9][0-9][0-9]')
);

-- Every tag number a fish has carried, old or current. Untagged fish have no row.
CREATE TABLE pit_tag (
    pit_tag     TEXT NOT NULL PRIMARY KEY
                CHECK (   (length(pit_tag) = 15 AND pit_tag NOT GLOB '*[^0-9]*')
                       OR (length(pit_tag) = 10 AND pit_tag NOT GLOB '*[^0-9A-F]*')),
    fish_id     TEXT NOT NULL REFERENCES fish (fish_id),
    UNIQUE (pit_tag, fish_id)          -- target for the two-column keys in capture
);
CREATE INDEX pit_tag_fish ON pit_tag (fish_id);

CREATE TABLE capture (
    capture_id      INTEGER PRIMARY KEY,
    fish_id         TEXT NOT NULL REFERENCES fish (fish_id),
    capture_date    TEXT NOT NULL CHECK (date(capture_date) IS capture_date),
    site_code       TEXT NOT NULL REFERENCES site (site_code),
    pit_tag         TEXT,
    old_pit_tag     TEXT,
    total_length_mm INTEGER CHECK (typeof(total_length_mm) IN ('integer', 'null') AND total_length_mm > 0),
    weight_kg       REAL    CHECK (typeof(weight_kg) IN ('real', 'null') AND weight_kg > 0),
    sex             TEXT NOT NULL DEFAULT 'U' CHECK (sex IN ('F', 'M', 'U')),
    UNIQUE (fish_id, capture_date),    -- same fish, same date = one capture
    -- A capture can only name tags that belong to its own fish.
    FOREIGN KEY (pit_tag, fish_id)     REFERENCES pit_tag (pit_tag, fish_id) ON UPDATE CASCADE,
    FOREIGN KEY (old_pit_tag, fish_id) REFERENCES pit_tag (pit_tag, fish_id) ON UPDATE CASCADE,
    CHECK (old_pit_tag IS NULL OR (pit_tag IS NOT NULL AND pit_tag <> old_pit_tag)),
    -- Catches a length in cm or a weight in g. In kg per cubic metre of length,
    -- the fish loaded so far run from 3.9 to 7.3.
    CHECK (weight_kg * 1e9 / (total_length_mm * total_length_mm * total_length_mm) BETWEEN 1 AND 30)
);
CREATE INDEX capture_pit_tag ON capture (pit_tag);
CREATE INDEX capture_old_pit_tag ON capture (old_pit_tag);

-- One row per tube of tissue.
CREATE TABLE sample (
    lab_id            TEXT NOT NULL PRIMARY KEY CHECK (lab_id GLOB 'CCG-[0-9][0-9]-[0-9][0-9][0-9][0-9]'),
    capture_id        INTEGER NOT NULL REFERENCES capture (capture_id),
    field_id          TEXT NOT NULL UNIQUE,
    project_id        TEXT NOT NULL REFERENCES project (project_id),
    tissue            TEXT NOT NULL CHECK (tissue IN ('fin clip', 'barbel')),
    preservative      TEXT,
    date_received     TEXT NOT NULL CHECK (date(date_received) IS date_received),
    received_by       TEXT NOT NULL REFERENCES staff (initials),
    freezer_box       TEXT NOT NULL,
    box_position      TEXT NOT NULL,
    pit_as_logged     TEXT,
    old_pit_as_logged TEXT,
    comments          TEXT,
    UNIQUE (freezer_box, box_position)
);
CREATE INDEX sample_capture ON sample (capture_id);
CREATE INDEX sample_project ON sample (project_id);

-- ---------------------------------------------------------------------
-- DNA plates, runs and calls
-- ---------------------------------------------------------------------

CREATE TABLE control (
    control_id   TEXT NOT NULL PRIMARY KEY,
    control_type TEXT NOT NULL CHECK (control_type IN ('positive', 'negative')),
    description  TEXT
);

CREATE TABLE dna_plate (
    dna_plate       TEXT NOT NULL PRIMARY KEY CHECK (dna_plate GLOB 'E[0-9][0-9]-[0-9][0-9]'),
    extraction_date TEXT NOT NULL CHECK (date(extraction_date) IS extraction_date),
    extracted_by    TEXT NOT NULL REFERENCES staff (initials)
);

-- One row per filled well: one extraction of a tube, or one control.
-- A re-extraction is simply another row for the same lab_id.
CREATE TABLE dna_well (
    dna_plate     TEXT NOT NULL REFERENCES dna_plate (dna_plate),
    well          TEXT NOT NULL CHECK (well GLOB '[A-H][0-1][0-9]' AND substr(well, 2) BETWEEN '01' AND '12'),
    lab_id        TEXT REFERENCES sample (lab_id),
    control_id    TEXT REFERENCES control (control_id),
    kit           TEXT,
    dna_ng_per_ul REAL CHECK (typeof(dna_ng_per_ul) IN ('real', 'null') AND dna_ng_per_ul >= 0),
    a260_a280     REAL CHECK (typeof(a260_a280) IN ('real', 'null') AND a260_a280 > 0),
    elution_ul    REAL CHECK (typeof(elution_ul) IN ('real', 'null') AND elution_ul > 0),
    comments      TEXT,
    PRIMARY KEY (dna_plate, well),
    CHECK ((lab_id IS NULL) <> (control_id IS NULL))    -- a tube or a control, never both
);
CREATE INDEX dna_well_lab_id ON dna_well (lab_id);

CREATE TABLE genotyping_run (
    run_id      TEXT NOT NULL PRIMARY KEY CHECK (run_id GLOB 'R[0-9][0-9]-[0-9][0-9]'),
    run_date    TEXT NOT NULL CHECK (date(run_date) IS run_date),
    dna_plate   TEXT NOT NULL REFERENCES dna_plate (dna_plate),
    multiplex   TEXT NOT NULL REFERENCES multiplex (multiplex),
    instrument  TEXT,
    polymer     TEXT,
    bin_set     TEXT NOT NULL REFERENCES bin_set (bin_set),
    operator    TEXT NOT NULL REFERENCES staff (initials),
    purpose     TEXT,
    UNIQUE (run_id, dna_plate)         -- target for the two-column key in run_sample
);
CREATE INDEX genotyping_run_plate ON genotyping_run (dna_plate);

-- One row per .fsa file: one DNA well on one run. dna_plate is repeated here so
-- the keys can prove that the well is on the plate listed for the run.
CREATE TABLE run_sample (
    run_id      TEXT NOT NULL,
    well        TEXT NOT NULL,
    dna_plate   TEXT NOT NULL,
    sample_name TEXT NOT NULL,
    sample_file TEXT NOT NULL UNIQUE,
    PRIMARY KEY (run_id, well),
    FOREIGN KEY (run_id, dna_plate) REFERENCES genotyping_run (run_id, dna_plate),
    FOREIGN KEY (dna_plate, well)   REFERENCES dna_well (dna_plate, well),
    CHECK (sample_file = run_id || '_' || well || '_' || sample_name || '.fsa')
);
CREATE INDEX run_sample_well ON run_sample (dna_plate, well);

-- One row per file and locus, exactly as GeneMapper exported it. Nothing here
-- is corrected; v_call works out the corrected sizes.
CREATE TABLE allele_call (
    run_id      TEXT NOT NULL,
    well        TEXT NOT NULL,
    locus       TEXT NOT NULL REFERENCES locus (locus),
    allele_1    TEXT CHECK (allele_1 = 'OB' OR (allele_1 NOT GLOB '*[^0-9]*' AND length(allele_1) BETWEEN 2 AND 3)),
    allele_2    TEXT CHECK (allele_2 = 'OB' OR (allele_2 NOT GLOB '*[^0-9]*' AND length(allele_2) BETWEEN 2 AND 3)),
    size_1      REAL CHECK (typeof(size_1) IN ('real', 'null') AND size_1 > 0),
    size_2      REAL CHECK (typeof(size_2) IN ('real', 'null') AND size_2 > 0),
    height_1    INTEGER CHECK (typeof(height_1) IN ('integer', 'null') AND height_1 >= 0),
    height_2    INTEGER CHECK (typeof(height_2) IN ('integer', 'null') AND height_2 >= 0),
    PRIMARY KEY (run_id, well, locus),
    FOREIGN KEY (run_id, well) REFERENCES run_sample (run_id, well),
    -- An allele comes with its size and height or not at all.
    CHECK ((allele_1 IS NULL) = (size_1 IS NULL) AND (allele_1 IS NULL) = (height_1 IS NULL)),
    CHECK ((allele_2 IS NULL) = (size_2 IS NULL) AND (allele_2 IS NULL) = (height_2 IS NULL)),
    CHECK (allele_1 IS NOT NULL OR allele_2 IS NULL)
);
CREATE INDEX allele_call_locus ON allele_call (locus);

-- ---------------------------------------------------------------------
-- Triggers: checks that need to look at another table
-- ---------------------------------------------------------------------

-- A tube cannot arrive before the fish was caught.
CREATE TRIGGER sample_dates_insert BEFORE INSERT ON sample
WHEN NEW.date_received < (SELECT capture_date FROM capture WHERE capture_id = NEW.capture_id)
BEGIN SELECT RAISE(ABORT, 'sample: date_received is before the capture date'); END;

CREATE TRIGGER sample_dates_update BEFORE UPDATE OF date_received, capture_id ON sample
WHEN NEW.date_received < (SELECT capture_date FROM capture WHERE capture_id = NEW.capture_id)
BEGIN SELECT RAISE(ABORT, 'sample: date_received is before the capture date'); END;

-- A tube cannot be extracted before it arrived.
CREATE TRIGGER dna_well_dates_insert BEFORE INSERT ON dna_well
WHEN (SELECT extraction_date FROM dna_plate WHERE dna_plate = NEW.dna_plate)
   < (SELECT date_received FROM sample WHERE lab_id = NEW.lab_id)
BEGIN SELECT RAISE(ABORT, 'dna_well: plate was extracted before the tube was received'); END;

CREATE TRIGGER dna_well_dates_update BEFORE UPDATE OF dna_plate, lab_id ON dna_well
WHEN (SELECT extraction_date FROM dna_plate WHERE dna_plate = NEW.dna_plate)
   < (SELECT date_received FROM sample WHERE lab_id = NEW.lab_id)
BEGIN SELECT RAISE(ABORT, 'dna_well: plate was extracted before the tube was received'); END;

-- A plate cannot be run before it was extracted.
CREATE TRIGGER genotyping_run_dates_insert BEFORE INSERT ON genotyping_run
WHEN NEW.run_date < (SELECT extraction_date FROM dna_plate WHERE dna_plate = NEW.dna_plate)
BEGIN SELECT RAISE(ABORT, 'genotyping_run: run_date is before the plate was extracted'); END;

CREATE TRIGGER genotyping_run_dates_update BEFORE UPDATE OF run_date, dna_plate ON genotyping_run
WHEN NEW.run_date < (SELECT extraction_date FROM dna_plate WHERE dna_plate = NEW.dna_plate)
BEGIN SELECT RAISE(ABORT, 'genotyping_run: run_date is before the plate was extracted'); END;

-- A run cannot use a bin set whose corrections have not been entered.
CREATE TRIGGER genotyping_run_bins_insert BEFORE INSERT ON genotyping_run
WHEN EXISTS (SELECT 1 FROM locus l WHERE l.multiplex = NEW.multiplex
             AND NOT EXISTS (SELECT 1 FROM locus_bin b WHERE b.locus = l.locus AND b.bin_set = NEW.bin_set))
BEGIN SELECT RAISE(ABORT, 'genotyping_run: locus_bin has no correction for this bin set at one or more loci'); END;

CREATE TRIGGER genotyping_run_bins_update BEFORE UPDATE OF bin_set, multiplex ON genotyping_run
WHEN EXISTS (SELECT 1 FROM locus l WHERE l.multiplex = NEW.multiplex
             AND NOT EXISTS (SELECT 1 FROM locus_bin b WHERE b.locus = l.locus AND b.bin_set = NEW.bin_set))
BEGIN SELECT RAISE(ABORT, 'genotyping_run: locus_bin has no correction for this bin set at one or more loci'); END;

CREATE TRIGGER locus_bin_delete BEFORE DELETE ON locus_bin
WHEN EXISTS (SELECT 1 FROM genotyping_run WHERE bin_set = OLD.bin_set)
  OR EXISTS (SELECT 1 FROM bin_set WHERE bin_set = OLD.bin_set AND is_reporting = 1)
BEGIN SELECT RAISE(ABORT, 'locus_bin: this bin set is in use'); END;

-- Results can only be reported in a bin set that has a correction for every locus.
CREATE TRIGGER bin_set_reporting_insert BEFORE INSERT ON bin_set
WHEN NEW.is_reporting = 1
BEGIN SELECT RAISE(ABORT, 'bin_set: add the set with is_reporting = 0, fill locus_bin, then switch it on'); END;

CREATE TRIGGER bin_set_reporting_update BEFORE UPDATE OF is_reporting ON bin_set
WHEN NEW.is_reporting = 1
 AND EXISTS (SELECT 1 FROM locus l
             WHERE NOT EXISTS (SELECT 1 FROM locus_bin b WHERE b.locus = l.locus AND b.bin_set = NEW.bin_set))
BEGIN SELECT RAISE(ABORT, 'bin_set: locus_bin has no correction for this bin set at one or more loci'); END;

-- The name GeneMapper used must be the tube or control that is in that DNA well,
-- with or without _rr on the end.
CREATE TRIGGER run_sample_name_insert BEFORE INSERT ON run_sample
WHEN EXISTS (SELECT 1 FROM dna_well w
             WHERE w.dna_plate = NEW.dna_plate AND w.well = NEW.well
               AND NEW.sample_name <> COALESCE(w.lab_id, w.control_id)
               AND NEW.sample_name NOT GLOB COALESCE(w.lab_id, w.control_id) || '_rr*')
BEGIN SELECT RAISE(ABORT, 'run_sample: sample_name is not what the extraction log has in that well'); END;

CREATE TRIGGER run_sample_name_update BEFORE UPDATE ON run_sample
WHEN EXISTS (SELECT 1 FROM dna_well w
             WHERE w.dna_plate = NEW.dna_plate AND w.well = NEW.well
               AND NEW.sample_name <> COALESCE(w.lab_id, w.control_id)
               AND NEW.sample_name NOT GLOB COALESCE(w.lab_id, w.control_id) || '_rr*')
BEGIN SELECT RAISE(ABORT, 'run_sample: sample_name is not what the extraction log has in that well'); END;

-- A call must be at a locus that is in the run's multiplex.
CREATE TRIGGER allele_call_locus_insert BEFORE INSERT ON allele_call
WHEN (SELECT multiplex FROM locus WHERE locus = NEW.locus)
  <> (SELECT multiplex FROM genotyping_run WHERE run_id = NEW.run_id)
BEGIN SELECT RAISE(ABORT, 'allele_call: locus is not in this run''s multiplex'); END;

CREATE TRIGGER allele_call_locus_update BEFORE UPDATE OF run_id, locus ON allele_call
WHEN (SELECT multiplex FROM locus WHERE locus = NEW.locus)
  <> (SELECT multiplex FROM genotyping_run WHERE run_id = NEW.run_id)
BEGIN SELECT RAISE(ABORT, 'allele_call: locus is not in this run''s multiplex'); END;

-- ---------------------------------------------------------------------
-- Views
-- ---------------------------------------------------------------------

-- Every call with its tube, fish, corrected alleles and the usable / not usable
-- decision. The other views are built on this one, so the rule for a usable call
-- is written down once. Controls are included here, with lab_id and fish_id empty.
CREATE VIEW v_call AS
WITH sized AS (
    SELECT ac.*,
           rs.sample_file, rs.dna_plate, r.run_date, r.bin_set,
           w.lab_id, w.control_id, c.fish_id, l.panel_order,
           -- correction from the run's bin set to the reporting bin set
           b.add_to_get_v2
             - COALESCE((SELECT rb.add_to_get_v2
                         FROM bin_set s JOIN locus_bin rb ON rb.bin_set = s.bin_set
                         WHERE s.is_reporting = 1 AND rb.locus = ac.locus), 0) AS shift_bp,
           CASE WHEN ac.allele_1 IS NULL                         THEN 'failed'
                WHEN ac.allele_1 = 'OB' OR ac.allele_2 = 'OB'    THEN 'OB'
                WHEN ac.height_1 < 150  OR ac.height_2 < 150     THEN 'low peak'
                ELSE 'usable' END AS call_result
    FROM allele_call ac
    JOIN run_sample rs     ON rs.run_id = ac.run_id AND rs.well = ac.well
    JOIN genotyping_run r  ON r.run_id = ac.run_id
    JOIN locus l           ON l.locus = ac.locus
    JOIN locus_bin b       ON b.bin_set = r.bin_set AND b.locus = ac.locus
    JOIN dna_well w        ON w.dna_plate = rs.dna_plate AND w.well = rs.well
    LEFT JOIN sample s     ON s.lab_id = w.lab_id
    LEFT JOIN capture c    ON c.capture_id = s.capture_id
),
corrected AS (
    -- One allele and a blank is a homozygote, so the blank takes the first allele.
    SELECT sized.*,
           CASE WHEN allele_1 <> 'OB' THEN CAST(allele_1 AS INTEGER) + shift_bp END AS c1,
           CASE WHEN COALESCE(allele_2, allele_1) <> 'OB'
                THEN CAST(COALESCE(allele_2, allele_1) AS INTEGER) + shift_bp END AS c2
    FROM sized
)
SELECT run_id, run_date, dna_plate, well, sample_file,
       lab_id, control_id, fish_id,
       locus, panel_order, bin_set,
       allele_1, allele_2, size_1, size_2, height_1, height_2,
       min(c1, c2) AS allele_a,
       max(c1, c2) AS allele_b,
       call_result,
       (call_result = 'usable') AS is_usable
FROM corrected;

-- One row per tube.
CREATE VIEW v_sample_status AS
WITH plates AS (
    SELECT w.lab_id, p.dna_plate, p.extraction_date,
           row_number() OVER (PARTITION BY w.lab_id
                              ORDER BY p.extraction_date DESC, p.dna_plate DESC) AS newest
    FROM dna_well w JOIN dna_plate p ON p.dna_plate = w.dna_plate
    WHERE w.lab_id IS NOT NULL
),
runs AS (
    SELECT DISTINCT w.lab_id
    FROM run_sample rs JOIN dna_well w ON w.dna_plate = rs.dna_plate AND w.well = rs.well
    WHERE w.lab_id IS NOT NULL
),
usable AS (
    SELECT lab_id, count(DISTINCT locus) AS n_loci
    FROM v_call
    WHERE is_usable = 1 AND lab_id IS NOT NULL
    GROUP BY lab_id
)
SELECT s.lab_id,
       s.project_id,
       c.fish_id,
       c.site_code,
       si.site_name,
       c.capture_date           AS date_collected,
       s.date_received,
       p.dna_plate              AS latest_dna_plate,
       p.extraction_date        AS latest_plate_date,
       COALESCE(u.n_loci, 0)    AS usable_loci,
       CASE WHEN p.dna_plate IS NULL       THEN 'received'
            WHEN r.lab_id IS NULL          THEN 'extracted'
            WHEN COALESCE(u.n_loci, 0) < 10 THEN 'incomplete'
            ELSE 'complete' END AS status
FROM sample s
JOIN capture c      ON c.capture_id = s.capture_id
JOIN site si        ON si.site_code = c.site_code
LEFT JOIN plates p  ON p.lab_id = s.lab_id AND p.newest = 1
LEFT JOIN runs r    ON r.lab_id = s.lab_id
LEFT JOIN usable u  ON u.lab_id = s.lab_id
ORDER BY s.lab_id;

-- One row per capture.
CREATE VIEW v_fish_history AS
WITH tag_order AS (
    -- The current tag is the newest one that was never written down as an old tag.
    SELECT c.fish_id, c.pit_tag,
           row_number() OVER (PARTITION BY c.fish_id ORDER BY c.capture_date DESC) AS newest
    FROM capture c
    WHERE c.pit_tag IS NOT NULL
      AND NOT EXISTS (SELECT 1 FROM capture o
                      WHERE o.fish_id = c.fish_id AND o.old_pit_tag = c.pit_tag)
)
SELECT c.fish_id,
       t.pit_tag                                       AS current_pit_tag,
       row_number() OVER w                             AS capture_number,
       c.capture_date,
       c.site_code,
       si.site_name,
       c.total_length_mm,
       c.weight_kg,
       c.sex,
       CAST(julianday(c.capture_date)
            - julianday(lag(c.capture_date) OVER w) AS INTEGER) AS days_since_previous,
       c.total_length_mm - lag(c.total_length_mm) OVER w        AS growth_mm
FROM capture c
JOIN site si          ON si.site_code = c.site_code
LEFT JOIN tag_order t ON t.fish_id = c.fish_id AND t.newest = 1
WINDOW w AS (PARTITION BY c.fish_id ORDER BY c.capture_date)
ORDER BY c.fish_id, c.capture_date;

-- One row per fish and locus with at least one usable call.
CREATE VIEW v_fish_genotype AS
WITH tally AS (
    SELECT fish_id, locus, panel_order, allele_a, allele_b, count(*) AS n
    FROM v_call
    WHERE is_usable = 1 AND fish_id IS NOT NULL
    GROUP BY fish_id, locus, panel_order, allele_a, allele_b
),
ranked AS (
    SELECT tally.*,
           sum(n) OVER (PARTITION BY fish_id, locus) AS total,
           row_number() OVER (PARTITION BY fish_id, locus ORDER BY n DESC, allele_a, allele_b) AS place
    FROM tally
)
SELECT fish_id,
       locus,
       panel_order,
       CASE WHEN 2 * n > total THEN allele_a END AS allele_a,
       CASE WHEN 2 * n > total THEN allele_b END AS allele_b,
       total                                     AS usable_calls,
       n                                         AS agreeing_calls,
       CASE WHEN 2 * n > total THEN 'ok' ELSE 'conflict' END AS genotype_status
FROM ranked
WHERE place = 1
ORDER BY fish_id, panel_order;

-- One row per fish with a genotype at 10 or more loci.
CREATE VIEW v_genepop AS
WITH first_capture AS (
    SELECT fish_id, site_code,
           row_number() OVER (PARTITION BY fish_id ORDER BY capture_date) AS capture_number
    FROM capture
),
coded AS (
    SELECT fish_id, locus, printf('%03d%03d', allele_a, allele_b) AS code
    FROM v_fish_genotype
    WHERE genotype_status = 'ok'
)
SELECT f.site_code AS population,
       g.fish_id,
       COALESCE(max(CASE g.locus WHEN 'Afu68'   THEN g.code END), '000000') AS afu68,
       COALESCE(max(CASE g.locus WHEN 'Afu68b'  THEN g.code END), '000000') AS afu68b,
       COALESCE(max(CASE g.locus WHEN 'AciG35'  THEN g.code END), '000000') AS acig35,
       COALESCE(max(CASE g.locus WHEN 'AciG110' THEN g.code END), '000000') AS acig110,
       COALESCE(max(CASE g.locus WHEN 'AfuG9'   THEN g.code END), '000000') AS afug9,
       COALESCE(max(CASE g.locus WHEN 'AfuG56'  THEN g.code END), '000000') AS afug56,
       COALESCE(max(CASE g.locus WHEN 'AfuG63'  THEN g.code END), '000000') AS afug63,
       COALESCE(max(CASE g.locus WHEN 'AfuG74'  THEN g.code END), '000000') AS afug74,
       COALESCE(max(CASE g.locus WHEN 'AfuG112' THEN g.code END), '000000') AS afug112,
       COALESCE(max(CASE g.locus WHEN 'AfuG160' THEN g.code END), '000000') AS afug160,
       COALESCE(max(CASE g.locus WHEN 'AfuG195' THEN g.code END), '000000') AS afug195,
       COALESCE(max(CASE g.locus WHEN 'Spl120'  THEN g.code END), '000000') AS spl120
FROM coded g
JOIN first_capture f ON f.fish_id = g.fish_id AND f.capture_number = 1
GROUP BY f.site_code, g.fish_id
HAVING count(*) >= 10
ORDER BY f.site_code, g.fish_id;

COMMIT;
```

## sturgeon.sqlite

[Open the file](output/sturgeon.sqlite) · SQLite database, 940 KB

**Table: staff** (7 rows)

| initials | full\_name | role |
|---|---|---|
| MW | Minh Webb | Lab manager |
| KP | Karen Peters | Population geneticist |
| RM | Reggie Maldonado | Data systems |
| JV | Justin Vandenberg | Senior lab tech |
| LC | Logan Chavez | Lab tech |
| SF | Sergio Franklin | Lab tech |
| EC | Earl Carpenter | Client projects |

**Table: project** (3 rows)

| project\_id | title | client | start\_date | end\_date |
|---|---|---|---|---|
| P-2401 | Detroit River adult setline survey | Huron-Erie Sturgeon Partnership | 2024-04-15 |   |
| P-2402 | St. Clair River adult setline survey | Huron-Erie Sturgeon Partnership | 2024-04-15 |   |
| P-2405 | Juvenile gill net survey | Anchor Bay Fisheries Trust | 2024-07-22 |   |

**Table: site** (8 rows)

| site\_code | site\_name | water | latitude | longitude |
|---|---|---|---|---|
| FIR | Fighting Island Reef | Detroit River | 42.2331 | -83.1147 |
| GRI | Grassy Island Reef | Detroit River | 42.2215 | -83.1338 |
| BIR | Belle Isle Reef | Detroit River | 42.3468 | -82.9562 |
| FWR | Fort Wayne Reef | Detroit River | 42.2979 | -83.0921 |
| PAC | Pointe Aux Chenes Reef | St. Clair River, North Channel | 42.6187 | -82.5793 |
| HLR | Harts Light Reef | St. Clair River | 42.7071 | -82.4946 |
| PTH | Port Huron | St. Clair River, head | 42.9986 | -82.4231 |
| ANB | Anchor Bay | Lake St. Clair | 42.6119 | -82.7482 |

**Table: site\_alias** (30 rows)

| alias | site\_code |
|---|---|
| FIR | FIR |
| Fighting Island Reef | FIR |
| Fighting Is. | FIR |
| Fighting Island | FIR |
| GRI | GRI |
| Grassy Island Reef | GRI |
| Grassy Is. | GRI |
| Grassy Island | GRI |
| BIR | BIR |
| Belle Isle Reef | BIR |
| Belle Isle | BIR |
| B. Isle | BIR |
| FWR | FWR |
| Fort Wayne Reef | FWR |
| Ft. Wayne | FWR |

… (15 more rows in the original file)

**Table: multiplex** (3 rows)

| multiplex | panel\_name |
|---|---|
| MP1 | LS12\_MP1 |
| MP2 | LS12\_MP2 |
| MP3 | LS12\_MP3 |

**Table: locus** (12 rows)

| locus | locus\_label | panel\_order | multiplex | dye | repeat\_bp |
|---|---|---|---|---|---|
| Afu68 | Afu 68 | 1 | MP1 | B | 4 |
| Afu68b | Afu 68b | 2 | MP1 | G | 4 |
| AciG35 | AciG 35 | 3 | MP1 | Y | 4 |
| AciG110 | AciG 110 | 4 | MP1 | R | 4 |
| AfuG9 | AfuG 9 | 5 | MP2 | B | 4 |
| AfuG56 | AfuG 56 | 6 | MP2 | G | 4 |
| AfuG63 | AfuG 63 | 7 | MP2 | Y | 4 |
| AfuG74 | AfuG 74 | 8 | MP2 | R | 4 |
| AfuG112 | AfuG 112 | 9 | MP3 | B | 4 |
| AfuG160 | AfuG 160 | 10 | MP3 | G | 4 |
| AfuG195 | AfuG 195 | 11 | MP3 | Y | 4 |
| Spl120 | Spl 120 | 12 | MP3 | R | 4 |

**Table: bin\_set** (2 rows)

| bin\_set | is\_reporting | comments |
|---|---|---|
| v1 | 0 | Used up to the bin re-anchoring of September 2025 |
| v2 | 1 | Bins re-anchored September 2025. The sizes we report in. |

**Table: locus\_bin** (24 rows)

| bin\_set | locus | add\_to\_get\_v2 | min\_size\_bp | max\_size\_bp | comments |
|---|---|---|---|---|---|
| v1 | Afu68 | 0 |   |   |   |
| v2 | Afu68 | 0 | 112 | 168 |   |
| v1 | Afu68b | 2 |   |   | bins re-anchored Sept 2025 |
| v2 | Afu68b | 0 | 158 | 202 |   |
| v1 | AciG35 | 0 |   |   |   |
| v2 | AciG35 | 0 | 220 | 260 |   |
| v1 | AciG110 | 0 |   |   |   |
| v2 | AciG110 | 0 | 188 | 240 |   |
| v1 | AfuG9 | 0 |   |   |   |
| v2 | AfuG9 | 0 | 116 | 156 |   |
| v1 | AfuG56 | 0 |   |   |   |
| v2 | AfuG56 | 0 | 252 | 292 |   |
| v1 | AfuG63 | 0 |   |   |   |
| v2 | AfuG63 | 0 | 127 | 151 |   |
| v1 | AfuG74 | 0 |   |   |   |

… (9 more rows in the original file)

**Table: fish** (241 rows)

- fish\_id
- LS-0001
- LS-0002
- LS-0003
- LS-0004
- LS-0005
- LS-0006
- LS-0007
- LS-0008
- LS-0009
- LS-0010
- LS-0011
- LS-0012
- LS-0013
- LS-0014
- LS-0015

… (226 more rows in the original file)

**Table: pit\_tag** (220 rows)

| pit\_tag | fish\_id |
|---|---|
| 989001099096436 | LS-0001 |
| 989001050827474 | LS-0002 |
| 989001097839471 | LS-0003 |
| 989001033161365 | LS-0004 |
| 989001049517601 | LS-0005 |
| 4BB8F8079A | LS-0006 |
| 989001079987074 | LS-0007 |
| 4B6D1CD2A9 | LS-0008 |
| 4BFC809220 | LS-0009 |
| 989001025654853 | LS-0010 |
| 989001044277139 | LS-0011 |
| 989001004121134 | LS-0012 |
| 989001010363718 | LS-0013 |
| 989001068309312 | LS-0014 |
| 989001083282314 | LS-0015 |

… (205 more rows in the original file)

**Table: capture** (283 rows)

| capture\_id | fish\_id | capture\_date | site\_code | pit\_tag | old\_pit\_tag | total\_length\_mm | weight\_kg | sex |
|---|---|---|---|---|---|---|---|---|
| 1 | LS-0001 | 2024-05-06 | GRI | 989001099096436 |   | 1305 | 14.8 | M |
| 2 | LS-0002 | 2024-05-06 | PAC | 989001050827474 |   | 1425 | 20.2 | M |
| 3 | LS-0003 | 2024-05-06 | PAC | 989001097839471 |   | 1395 | 16.2 | M |
| 4 | LS-0004 | 2024-05-07 | FIR | 989001033161365 |   | 1555 | 23.3 | M |
| 5 | LS-0005 | 2024-05-08 | BIR | 989001049517601 |   | 1315 | 13.9 | M |
| 6 | LS-0006 | 2024-05-08 | FIR | 4BB8F8079A |   | 1205 | 10.2 | M |
| 7 | LS-0007 | 2024-05-08 | HLR | 989001079987074 |   | 1490 | 20.4 | F |
| 8 | LS-0008 | 2024-05-08 | PAC | 4B6D1CD2A9 |   | 1515 | 23 | F |
| 9 | LS-0009 | 2024-05-08 | PTH | 4BFC809220 |   | 1350 | 16.2 | M |
| 10 | LS-0010 | 2024-05-09 | GRI | 989001025654853 |   | 1445 | 20.9 | M |
| 11 | LS-0011 | 2024-05-10 | FWR | 989001044277139 |   | 1250 | 12.3 | U |
| 12 | LS-0012 | 2024-05-10 | HLR | 989001004121134 |   | 1540 | 25.2 | F |
| 13 | LS-0013 | 2024-05-10 | PAC | 989001010363718 |   | 1510 | 21 | F |
| 14 | LS-0014 | 2024-05-14 | BIR | 989001068309312 |   | 1255 | 13 | U |
| 15 | LS-0015 | 2024-05-15 | FWR | 989001083282314 |   | 1465 | 18.9 | M |

… (268 more rows in the original file)

**Table: sample** (295 rows)

| lab\_id | capture\_id | field\_id | project\_id | tissue | preservative | date\_received | received\_by | freezer\_box | box\_position | pit\_as\_logged | old\_pit\_as\_logged | comments |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CCG-24-0001 | 1 | GRI24-01 | P-2401 | fin clip | EtOH | 2024-05-13 | JV | TIS-24-1 | A1 | 989001099096436 |   |   |
| CCG-24-0002 | 2 | PAC24-01 | P-2402 | fin clip | EtOH | 2024-05-13 | JV | TIS-24-1 | A2 | 989.001050827474 |   |   |
| CCG-24-0003 | 3 | PAC24-02 | P-2402 | fin clip | EtOH | 2024-05-13 | JV | TIS-24-1 | A3 | 989.001097839471 |   |   |
| CCG-24-0004 | 4 | FIR24-01 | P-2401 | fin clip | EtOH | 2024-05-13 | JV | TIS-24-1 | A4 | 989.001033161365 |   |   |
| CCG-24-0005 | 5 | BIR24-01 | P-2401 | fin clip | EtOH | 2024-05-13 | JV | TIS-24-1 | A5 | 989001049517601 |   |   |
| CCG-24-0006 | 6 | FIR24-02 | P-2401 | fin clip | EtOH | 2024-05-13 | JV | TIS-24-1 | A6 | 4BB8F8079A |   |   |
| CCG-24-0007 | 7 | HLR24-01 | P-2402 | fin clip | EtOH | 2024-05-13 | JV | TIS-24-1 | A7 | 989001079987074 |   |   |
| CCG-24-0008 | 8 | PAC24-03 | P-2402 | fin clip | EtOH | 2024-05-13 | JV | TIS-24-1 | A8 | 4B6D1CD2A9 |   | old hook wound |
| CCG-24-0009 | 9 | PTH24-01 | P-2402 | fin clip | EtOH | 2024-05-13 | JV | TIS-24-1 | A9 | 4BFC809220 |   |   |
| CCG-24-0010 | 10 | GRI24-02 | P-2401 | fin clip | EtOH | 2024-05-13 | JV | TIS-24-1 | B1 | 989.001025654853 |   | label smudged, checked against field sheet |
| CCG-24-0011 | 11 | FWR24-01 | P-2401 | fin clip | EtOH | 2024-05-13 | JV | TIS-24-1 | B2 | 989.001044277139 |   |   |
| CCG-24-0012 | 12 | HLR24-02 | P-2402 | fin clip | EtOH | 2024-05-13 | JV | TIS-24-1 | B3 | 989 001004121134 |   |   |
| CCG-24-0013 | 13 | PAC24-04 | P-2402 | fin clip | EtOH | 2024-05-13 | JV | TIS-24-1 | B4 | 989001010363718 |   | running ripe |
| CCG-24-0014 | 14 | BIR24-02 | P-2401 | fin clip | EtOH | 2024-05-20 | LC | TIS-24-1 | B5 | 989001068309312 |   |   |
| CCG-24-0015 | 15 | FWR24-02 | P-2401 | fin clip | EtOH | 2024-05-20 | LC | TIS-24-1 | B6 | 989001083282314 |   |   |

… (280 more rows in the original file)

**Table: control** (2 rows)

| control\_id | control\_type | description |
|---|---|---|
| POS-01 | positive | Reference DNA, not extracted here |
| NTC | negative | No-template control |

**Table: dna\_plate** (7 rows)

| dna\_plate | extraction\_date | extracted\_by |
|---|---|---|
| E24-01 | 2024-10-01 | LC |
| E24-02 | 2024-11-05 | LC |
| E25-01 | 2025-07-08 | LC |
| E25-02 | 2025-09-23 | SF |
| E25-03 | 2025-11-04 | SF |
| E26-01 | 2026-07-14 | SF |
| E26-02 | 2026-09-29 | LC |

**Table: dna\_well** (310 rows)

| dna\_plate | well | lab\_id | control\_id | kit | dna\_ng\_per\_ul | a260\_a280 | elution\_ul | comments |
|---|---|---|---|---|---|---|---|---|
| E24-01 | A01 | CCG-24-0001 |   | DNeasy 96 | 23.6 | 1.82 | 100 |   |
| E24-01 | B01 | CCG-24-0002 |   | DNeasy 96 | 3.7 | 1.69 | 100 |   |
| E24-01 | C01 | CCG-24-0003 |   | DNeasy 96 | 37 | 1.94 | 100 |   |
| E24-01 | D01 | CCG-24-0004 |   | DNeasy 96 | 32.7 | 1.76 | 100 |   |
| E24-01 | E01 | CCG-24-0005 |   | DNeasy 96 | 39.3 | 1.93 | 100 |   |
| E24-01 | F01 | CCG-24-0006 |   | DNeasy 96 | 15.1 | 1.87 | 100 |   |
| E24-01 | G01 | CCG-24-0007 |   | DNeasy 96 | 24.7 | 1.89 | 100 |   |
| E24-01 | H01 | CCG-24-0008 |   | DNeasy 96 | 24.1 | 1.83 | 100 |   |
| E24-01 | A02 | CCG-24-0009 |   | DNeasy 96 | 28.6 | 1.9 | 100 |   |
| E24-01 | B02 | CCG-24-0010 |   | DNeasy 96 | 21.9 | 1.9 | 100 |   |
| E24-01 | C02 | CCG-24-0011 |   | DNeasy 96 | 32.2 | 1.78 | 100 |   |
| E24-01 | D02 | CCG-24-0012 |   | DNeasy 96 | 22.8 | 1.87 | 100 |   |
| E24-01 | E02 | CCG-24-0013 |   | DNeasy 96 | 16.7 | 1.88 | 100 |   |
| E24-01 | F02 | CCG-24-0014 |   | DNeasy 96 | 24.1 | 1.83 | 100 |   |
| E24-01 | G02 | CCG-24-0015 |   | DNeasy 96 | 21.1 | 1.96 | 100 |   |

… (295 more rows in the original file)

**Table: genotyping\_run** (30 rows)

| run\_id | run\_date | dna\_plate | multiplex | instrument | polymer | bin\_set | operator | purpose |
|---|---|---|---|---|---|---|---|---|
| R24-01 | 2024-10-08 | E24-01 | MP1 | 3500 | POP-7 | v1 | JV | first pass |
| R24-02 | 2024-10-09 | E24-01 | MP2 | 3500 | POP-7 | v1 | JV | first pass |
| R24-03 | 2024-10-10 | E24-01 | MP3 | 3500 | POP-7 | v1 | JV | first pass |
| R24-04 | 2024-10-22 | E24-01 | MP1 | 3500 | POP-7 | v1 | JV | rerun, failed loci + QC repeats |
| R24-05 | 2024-10-23 | E24-01 | MP2 | 3500 | POP-7 | v1 | JV | rerun, failed loci + QC repeats |
| R24-06 | 2024-10-24 | E24-01 | MP3 | 3500 | POP-7 | v1 | JV | rerun, failed loci + QC repeats |
| R24-07 | 2024-11-12 | E24-02 | MP1 | 3500 | POP-7 | v1 | LC | first pass |
| R24-08 | 2024-11-12 | E24-02 | MP2 | 3500 | POP-7 | v1 | LC | first pass |
| R24-09 | 2024-11-13 | E24-02 | MP3 | 3500 | POP-7 | v1 | LC | first pass |
| R25-01 | 2025-07-15 | E25-01 | MP1 | 3500 | POP-7 | v1 | SF | first pass |
| R25-02 | 2025-07-16 | E25-01 | MP2 | 3500 | POP-7 | v1 | SF | first pass |
| R25-03 | 2025-07-17 | E25-01 | MP3 | 3500 | POP-7 | v1 | SF | first pass |
| R25-04 | 2025-09-30 | E25-02 | MP1 | 3500 | POP-7 | v2 | SF | first pass |
| R25-05 | 2025-10-01 | E25-02 | MP2 | 3500 | POP-7 | v2 | SF | first pass |
| R25-06 | 2025-10-02 | E25-02 | MP3 | 3500 | POP-7 | v2 | SF | first pass |

… (15 more rows in the original file)

**Table: run\_sample** (1,034 rows)

| run\_id | well | dna\_plate | sample\_name | sample\_file |
|---|---|---|---|---|
| R24-01 | A01 | E24-01 | CCG-24-0001 | R24-01\_A01\_CCG-24-0001.fsa |
| R24-01 | B01 | E24-01 | CCG-24-0002 | R24-01\_B01\_CCG-24-0002.fsa |
| R24-01 | C01 | E24-01 | CCG-24-0003 | R24-01\_C01\_CCG-24-0003.fsa |
| R24-01 | D01 | E24-01 | CCG-24-0004 | R24-01\_D01\_CCG-24-0004.fsa |
| R24-01 | E01 | E24-01 | CCG-24-0005 | R24-01\_E01\_CCG-24-0005.fsa |
| R24-01 | F01 | E24-01 | CCG-24-0006 | R24-01\_F01\_CCG-24-0006.fsa |
| R24-01 | G01 | E24-01 | CCG-24-0007 | R24-01\_G01\_CCG-24-0007.fsa |
| R24-01 | H01 | E24-01 | CCG-24-0008 | R24-01\_H01\_CCG-24-0008.fsa |
| R24-01 | A02 | E24-01 | CCG-24-0009 | R24-01\_A02\_CCG-24-0009.fsa |
| R24-01 | B02 | E24-01 | CCG-24-0010 | R24-01\_B02\_CCG-24-0010.fsa |
| R24-01 | C02 | E24-01 | CCG-24-0011 | R24-01\_C02\_CCG-24-0011.fsa |
| R24-01 | D02 | E24-01 | CCG-24-0012 | R24-01\_D02\_CCG-24-0012.fsa |
| R24-01 | E02 | E24-01 | CCG-24-0013 | R24-01\_E02\_CCG-24-0013.fsa |
| R24-01 | F02 | E24-01 | CCG-24-0014 | R24-01\_F02\_CCG-24-0014.fsa |
| R24-01 | G02 | E24-01 | CCG-24-0015 | R24-01\_G02\_CCG-24-0015.fsa |

… (1,019 more rows in the original file)

**Table: allele\_call** (4,136 rows)

| run\_id | well | locus | allele\_1 | allele\_2 | size\_1 | size\_2 | height\_1 | height\_2 |
|---|---|---|---|---|---|---|---|---|
| R24-01 | A01 | Afu68 | 124 | 156 | 124.03 | 155.93 | 4530 | 4301 |
| R24-01 | A01 | Afu68b | 160 | 164 | 162.1 | 166.16 | 3688 | 3473 |
| R24-01 | A01 | AciG35 | 244 | 260 | 244.14 | 260.11 | 2081 | 1425 |
| R24-01 | A01 | AciG110 |   |   |   |   |   |   |
| R24-01 | B01 | Afu68 |   |   |   |   |   |   |
| R24-01 | B01 | Afu68b | 172 | 188 | 174.09 | 190.11 | 4283 | 2765 |
| R24-01 | B01 | AciG35 | 240 | 240 | 240.09 | 240.09 | 107 | 107 |
| R24-01 | B01 | AciG110 |   |   |   |   |   |   |
| R24-01 | C01 | Afu68 | 120 | 132 | 120.14 | 132.1 | 3198 | 2932 |
| R24-01 | C01 | Afu68b | 172 | 196 | 174.12 | 197.95 | 2610 | 2230 |
| R24-01 | C01 | AciG35 | 240 | 252 | 240.09 | 252.1 | 3171 | 2876 |
| R24-01 | C01 | AciG110 | 188 | 204 | 188.08 | 204.03 | 1369 | 971 |
| R24-01 | D01 | Afu68 | 112 | 136 | 112.13 | 135.97 | 7021 | 5816 |
| R24-01 | D01 | Afu68b | 156 | 196 | 157.93 | 198.31 | 2875 | 1889 |
| R24-01 | D01 | AciG35 | 240 | 256 | 240.14 | 256.08 | 3737 | 3515 |

… (4,121 more rows in the original file)
