# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 26-1187\_walkthrough.xlsx

[Open the file](output/26-1187_walkthrough.xlsx) · Excel workbook, 15 KB

**Sheet: Counts**

| 26-1187 run through the LISTPREP charts, rev 1 |   |   |   |   |
|---|---|---|---|---|
| Every dropped record, reason and KEPT\_SEQ, every foreign record, and every name line, address and flag in the mail file also matches Olga's workbook. Seeds were counted, not compared line by line. |   |   |   |   |
| Count sheet line | Charts | Olga | Same? | Chart step |
| Records in | 1164 | 1164 | Yes | L-80 |
| Foreign, set aside | 6 | 6 | Yes | L-185 |
| NN  No name | 0 | 0 | Yes | L-218 |
| MV  Moved, can't deliver | 21 | 21 | Yes | L-245 |
| MU  Moved, new address not available | 7 | 7 | Yes | L-255 |
| BA  Bad address | 36 | 36 | Yes | L-295 |
| SC  Client do-not-mail | 18 | 18 | Yes | L-335 |
| SH  House do-not-mail | 12 | 12 | Yes | L-345 |
| DU  Duplicate | 118 | 118 | Yes | L-430 |
| Total drops | 212 | 212 | Yes | L-490 |
| Client pieces to mail | 946 | 946 | Yes | L-460 |
| Seeds | 6 | 6 | Yes | L-480 |
| Total to presort | 952 | 952 | Yes | L-490 |
| Check: foreign + drops + client pieces | 1164 | 1164 | Yes | L-500 |
| Drops not counting DU | 94 | 94 | Yes | L-510 |
| as % of records in | 0.0808 | 0.0808 | Yes | L-510 |
| ticket limit | 0.07 | 0.07 | Yes | L-510 |
| Status | HOLD | HOLD | Yes | L-545 |
| Hold reason | Drops over limit | Drops over limit | Yes | L-515 |
| New address used | 46 | 46 | Yes | L-235 |
| Move flagged, old address kept | 0 | 0 | Yes | L-265 |
| Missing apt number | 27 | 27 | Yes | L-285 |
| Non-automation | 0 | 0 | Yes | L-298 |
| Substitute name line | 11 | 11 | Yes | L-215 |
| Household name line | 43 | 43 | Yes | L-455 |

**Sheet: Step by step**

| Sheet | Step | What it says | Times reached | Yes | No |
|---|---|---|---|---|---|
| 3 | L-10 | Whoever runs the job fills in or fixes JOB\_options.csv from ticket | 1 |   |   |
| 3 | L-20 | Same person starts LISTPREP, types in the job number | 1 |   |   |
| 3 | L-30 | Delete every output file left from an earlier run of this job | 1 |   |   |
| 3 | L-40 | Read JOB\_options.csv | 1 |   |   |
| 3 | L-50 | Is every option an allowed value? | 1 | 1 | 0 |
| 3 | L-55 | STOP. Say which option is wrong. No files made | 0 |   |   |
| 3 | L-60 | Are the addressed, house do-not-mail and seeds files there? | 1 | 1 | 0 |
| 3 | L-65 | STOP. Say which file is missing. No files made | 0 |   |   |
| 3 | L-68 | Whoever runs the job fixes it, with Judy if it is the ticket | 0 |   |   |
| 3 | L-70 | CLIENT\_DNM = Y? | 1 | 1 | 0 |
| 3 | L-75 | Is JOB\_clientDNM.csv there? | 1 | 1 | 0 |
| 3 | L-80 | Read JOB\_addressed.csv, count records in | 1 |   |   |
| 3 | L-90 | Is every LIST code in the file on LIST\_ORDER? | 1 | 1 | 0 |
| 3 | L-100 | Records in = RECORDS on ticket? | 1 | 1 | 0 |
| 3 | L-105 | STOP. Show both counts. No files made | 0 |   |   |
| 3 | L-110 | Is NCOA\_DATE 95 days or less before MAIL\_DATE? | 1 | 1 | 0 |
| 3 | L-115 | STOP. Show how many days old NCOA will be. No files made | 0 |   |   |
| 3 | L-118 | Olga puts the list back through address software | 0 |   |   |
| 4 | L-130 | Read HOUSE\_DNM.csv, make a person key for each name | 1 |   |   |
| 4 | L-140 | CLIENT\_DNM = Y? | 1 | 1 | 0 |
| 4 | L-145 | Read JOB\_clientDNM.csv, make a key for each name | 1 |   |   |
| 4 | L-150 | Read next record from JOB\_addressed.csv | 1165 |   |   |
| 4 | L-160 | Was there one? | 1165 | 1164 | 1 |
| 4 | L-170 | Keep a copy of the record as it came in | 1164 |   |   |
| 4 | L-180 | Is COUNTRY blank, US or USA? | 1164 | 1158 | 6 |
| 4 | L-185 | Set aside as foreign, as it came in. Not a drop | 6 |   |   |
| 4 | L-190 | Is LAST filled in? | 1158 | 1131 | 27 |
| 4 | L-195 | Name line = FIRST and LAST | 1131 |   |   |
| 4 | L-200 | Is COMPANY filled in? | 27 | 16 | 11 |
| 4 | L-205 | Name line = COMPANY. Blank the COMPANY line | 16 |   |   |
| 4 | L-210 | NO\_NAME = S? | 11 | 11 | 0 |
| 4 | L-215 | Name line = SUB\_LINE | 11 |   |   |
| 4 | L-218 | Drop. REASON = NN | 0 |   |   |
| 5 | L-220 | NCOA\_OPT = U? | 1158 | 1158 | 0 |
| 5 | L-230 | Is NCOA code A, 91 or 92? | 1158 | 58 | 1100 |
| 5 | L-235 | Put the new address in. MOVED = Y | 58 |   |   |
| 5 | L-240 | Is NCOA code 01, 02 or 03? | 1100 | 21 | 1079 |
| 5 | L-245 | Drop. REASON = MV | 21 |   |   |
| 5 | L-250 | Is NCOA code 05, 14 or 19? | 1079 | 7 | 1072 |
| 5 | L-255 | Drop. REASON = MU | 7 |   |   |
| 5 | L-260 | Is NCOA code one of A, 91, 92, 01, 02, 03, 05, 14, 19? | 0 | 0 | 0 |
| 5 | L-265 | MOVED = F. Keep the client's address | 0 |   |   |
| 5 | L-270 | Is DPV Y or S? | 1072 | 1009 | 63 |
| 5 | L-280 | DPV = D? | 63 | 27 | 36 |
| 5 | L-285 | APT = Y (apt number missing) | 27 |   |   |
| 5 | L-290 | BAD\_ADDR = D? | 36 | 36 | 0 |
| 5 | L-295 | Drop. REASON = BA | 36 |   |   |
| 5 | L-298 | Mail at non-automation rate. NONAUTO = Y | 0 |   |   |
| 6 | L-300 | Make a person key using the address as it came in | 1094 |   |   |
| 6 | L-310 | MOVED = Y? | 1094 | 58 | 1036 |
| 6 | L-315 | Make a second person key using the new address | 58 |   |   |
| 6 | L-320 | CLIENT\_DNM = Y? | 1094 | 1094 | 0 |
| 6 | L-330 | Is either key on the client's do-not-mail file? | 1094 | 18 | 1076 |
| 6 | L-335 | Drop. REASON = SC | 18 |   |   |
| 6 | L-340 | Is either key on HOUSE\_DNM? | 1076 | 12 | 1064 |
| 6 | L-345 | Drop. REASON = SH | 12 |   |   |
| 6 | L-350 | Put the record in the work file for duplicates | 1064 |   |   |
| 7 | L-360 | DEDUPE = N? | 1 | 0 | 1 |
| 7 | L-370 | DEDUPE = H? | 1 | 1 | 0 |

… (46 more rows in the original file)

## LISTPREP\_flowcharts\_rev1.pdf

[Open the file](output/LISTPREP_flowcharts_rev1.pdf) · PDF, 306 KB

```
--- page 1 of 9 ---
LISTPREP: goals
Drawn
N. Pruitt, 11/19/2026
Rev
1
Sheet
1 of 9
What LISTPREP is for
LISTPREP does the list prep between the address software and the presort software. It takes the addressed list and the options on the job ticket, follows Olga's rules, and makes the mail file, drop list, foreign file 
and count sheet. Today Olga does this by hand in Excel and is the only one who can. From August 31 to November 9 that was 41 jobs and about 132 hours, 11.5 of them redoing six jobs.
What it covers
What it doesn't cover
• Checks before the job starts: options, files, record count, age of the NCOA run
• Foreign records, name lines, moves, bad addresses, do-not-mail, duplicates and seeds
• Every list prep option on the ticket
• The count check, and the status: RELEASE, HOLD or ERROR
• The mail file, drop list, foreign file and count sheet
• INTAKE, the address software and the presort software. They stay as they are.
• Keeping up the house do-not-mail list and making the seeds file. Both stay with Olga.
• Calling the client about a HOLD and releasing it (Judy), or stamping foreign pieces (Joseph)
• Catching an option copied wrong from the ticket. If the ticket says household and someone enters 
individual, LISTPREP can't tell.
How we'll tell in the spring
When. We count every job prepped from March 1 to April 30, 2027. Judy and Martha go over the results the week of May 3. If LISTPREP isn't in use by March 1, the two months start the day it is.
Normal job. 10,500 records or fewer (this fall's biggest was 10,497), with every file in the folder. Time runs from filling in the options to handing Judy the count sheet and drop list. Waiting on a client, or a rerun 
the client asked for, doesn't count.
Signed off
Martha Allen
Date
Judy Bryant
Date
Goal
This fall
It worked if
Where we look
1. A normal job takes no more than 30 
minutes of someone's time
1.75 to 4.75 hours a job, 2.9 on average, 
before any redo
Every normal job took 30 minutes or less
List prep log, with time in minutes
2. Anyone in the office can run it
Olga did all 41 jobs
At least three people besides Olga have each run a job without her 
help
List prep log, with a new "Run by" column
3. The counts always add up
Two jobs were off, by 14 and 206 records
On every job sent to presort, foreign + drops + client pieces = 
records in, and no job was redone over its counts
Check line on the count sheet in each job jacket; 
redo hours in the log
4. The client can see why each record was 
dropped
One client had to ask for a drop list by 
reason
Every client got a drop list with a reason on every record
List prep log, with a new "Drop list sent" column
All four together
6 of 41 jobs redone, 11.5 hours
No job redone for anything LISTPREP is meant to do or check
Redo hours and "What happened" in the log

--- page 2 of 9 ---
LISTPREP: system flowchart
Drawn
N. Pruitt, 11/19/2026
Rev
1
Sheet
2 of 9
Who does what
Judy
Opens the ticket. Gets the count sheet and drop list on every job. Calls the client on a HOLD and signs the count sheet.
Whoever runs the job
Fills in the options, starts LISTPREP, hands Judy the results, renames a hold file once Judy has signed.
Olga
Keeps up the house do-not-mail list and makes the seeds file. Runs presort. Finds out why when a job comes out in ERROR.
Joseph
Stamps the foreign pieces by hand.
Client
Sees every dropped record with its reason. On a HOLD, says OK or asks for a change.
ERROR: no mail file is made and nothing goes to presort.   Client wants a change: ticket or list is fixed and the job is run again (sheet 9).
Step numbers with I- are on the INTAKE chart, L- on sheets 3 to 9. S- steps are on this sheet only.
Symbols
Start or end
Step the computer does
Routine with its own chart,
or other software
Decision, one question
Read or write a file
Step a person does
Goes to same letter on this
sheet
Goes to another sheet or
chart
Address software
(CASS and NCOA)
Whoever runs the job fills in
options from Judy's ticket
Address software, run on the
client's do-not-mail names
Olga keeps up the house
do-not-mail list
Olga lists house seeds and
client seeds on the ticket
JOB_addressed.csv
JOB_options.csv
JOB_clientDNM.csv
(if ticket says Y)
HOUSE_DNM.csv
(shared drive)
JOB_seeds.csv
Whoever runs the
job starts LISTPREP
LISTPREP
Checks the job, applies
Olga's rules, counts,
sets the status
(sheets 3 to 8)
JOB_mail.csv
(status RELEASE)
JOB_mail_HOLD.csv
(status HOLD)
JOB_counts.csv
(every run)
JOB_drops.csv
(every run)
JOB_foreign.csv
(every run)
Presort software
(Olga runs it, as now)
Whoever ran the job renames
the hold file JOB_mail.csv
On HOLD, Judy calls client,
signs count sheet if OK
Judy gets both on every job,
sends drop list to client
Joseph stamps foreign
pieces by hand
I-70
L-10
S-10
S-20
S-30
L-80
L-40
L-145
L-130
L-470
L-20
L-30 to L-580
L-555
L-548
L-580
L-560
L-570
L-680
L-650
L-620 to L-640
L-590 to L-615
L-660

--- page 3 of 9 ---
LISTPREP: start and checks
Drawn
N. Pruitt, 11/19/2026
Rev
1
Sheet
3 of 9
L-50: a blank is not an allowed value. One exception: SUB_LINE
can be blank when NO_NAME is D. No options file also stops here.
Symbols
Start or end
Step the computer does
Routine with its own chart,
or other software
Decision, one question
Read or write a file
Step a person does
Goes to same letter on this
sheet
Goes to another sheet or
chart
From INTAKE I-90,
or sheet 9
Whoever runs the job fills in or
fixes JOB_options.csv from ticket
Same person starts LISTPREP,
types in the job number
Delete every output file left
from an earlier run of this job
Read JOB_options.csv
Is every option
an allowed value?
Are the addressed,
house do-not-mail and
seeds files there?
A
B
C
D
A
CLIENT_DNM = Y?
Is JOB_clientDNM.csv
there?
Read JOB_addressed.csv,
count records in
Is every LIST code
in the file on
LIST_ORDER?
Records in =
RECORDS on ticket?
Is NCOA_DATE 95 days
or less before
MAIL_DATE?
To sheet 4,
L-130
D
C
E
F
C
D
STOP. Say which option is wrong.
No files made
STOP. Say which file is missing.
No files made
Whoever runs the job fixes it,
with Judy if it is the ticket
B
E
F
STOP. Show both counts.
No files made
STOP. Show how many
days old NCOA will be.
No files made
Olga puts the list back
through address software
To INTAKE,
I-70
Yes
Yes
Yes
Yes
Yes
Yes
Yes
No
No
No
No
No
No
No
L-10
L-20
L-30
L-40
L-50
L-60
L-70
L-75
L-80
L-90
L-100
L-110
L-55
L-65
L-68
L-105
L-115
L-118

--- page 4 of 9 ---
LISTPREP: each record, country and name
Drawn
N. Pruitt, 11/19/2026
Rev
1
Sheet
4 of 9
How a drop works, on this sheet and sheets 5 to 7
A record is dropped once, for the first reason it hits, and is then finished.
It goes on the drop list as it came in, with its REASON code.
KEPT_SEQ stays blank except on duplicates (L-430).
The drop list is written at L-560 and the foreign file at L-570.
Person key: see the box on sheet 6. HOUSE_DNM is used on every job.
Symbols
Start or end
Step the computer does
Routine with its own chart,
or other software
Decision, one question
Read or write a file
Step a person does
Goes to same letter on this
sheet
Goes to another sheet or
chart
From sheet 3,
L-110
Read HOUSE_DNM.csv, make a
person key for each name
CLIENT_DNM = Y?
Read JOB_clientDNM.csv,
make a key for each name
Read next record from
JOB_addressed.csv
Was there one?
Keep a copy of the record
as it came in
A
N
To sheet 7,
L-360
A
Is COUNTRY blank,
US or USA?
Set aside as foreign, as it
came in. Not a drop
N
Is LAST filled in?
Name line = FIRST and LAST
To sheet 5,
L-220
P
Is COMPANY
filled in?
Name line = COMPANY.
Blank the COMPANY line
P
NO_NAME = S?
Name line = SUB_LINE
P
Drop. REASON = NN
N
Yes
Yes
No
No
No
Yes
Yes
No
Yes
No
Yes
No
L-130
L-140
L-145
L-150
L-160
L-170
L-180
L-185
L-190
L-195
L-200
L-205
L-210
L-215
L-218

--- page 5 of 9 ---
LISTPREP: each record, move and address
Drawn
N. Pruitt, 11/19/2026
Rev
1
Sheet
5 of 9
Why G skips the address check (L-235)
A new address is already confirmed. The DPV code on the record
is for the old address, so it is not looked at and APT stays blank.
NCOA codes
They are text: 01, not 1. Any other code, or blank,
means no move. Leave the record alone.
Symbols
Start or end
Step the computer does
Routine with its own chart,
or other software
Decision, one question
Read or write a file
Step a person does
Goes to same letter on this
sheet
Goes to another sheet or
chart
From sheet 4,
name line set
NCOA_OPT = U?
Is NCOA code
A, 91 or 92?
Is NCOA code
01, 02 or 03?
Is NCOA code
05, 14 or 19?
A
Is NCOA code one of
A, 91, 92, 01, 02, 03,
05, 14, 19?
A
MOVED = F. Keep the
client's address
A
Put the new address in.
MOVED = Y
G
Drop. REASON = MV
N
Drop. REASON = MU
N
A
Is DPV Y or S?
G
DPV = D?
APT = Y
(apt number missing)
G
BAD_ADDR = D?
Drop.
REASON = BA
N
G
To sheet 6,
L-300
N
To sheet 4,
L-150
Mail at non-automation rate.
NONAUTO = Y
Yes
No
Yes
No
Yes
No
Yes
No
Yes
No
Yes
No
Yes
No
Yes
No
L-220
L-230
L-240
L-250
L-260
L-265
L-235
L-245
L-255
L-270
L-280
L-285
L-290
L-295
L-298

--- page 6 of 9 ---
LISTPREP: each record, do-not-mail
Drawn
N. Pruitt, 11/19/2026
Rev
1
Sheet
6 of 9
How the keys are made
Person key
ZIP, ADDR1, ADDR2, name, first name
Household key (sheet 7 only)
ZIP, ADDR1, ADDR2, name
The parts
ZIP is the first five digits.
Name is LAST. No LAST: the company. Neither: SUB_LINE.
Use COMPANY as it came in, even if L-205 blanked it.
All capitals. Take out spaces and punctuation.
Which address
Do-not-mail: as it came in, and the new one if MOVED = Y.
Duplicates: only the address we are mailing to.
Do-not-mail is always by person, whatever DEDUPE says.
The do-not-mail files get the same person key.
One match is enough. Client's file first, then ours.
Symbols
Start or end
Step the computer does
Routine with its own chart,
or other software
Decision, one question
Read or write a file
Step a person does
Goes to same letter on this
sheet
Goes to another sheet or
chart
From sheet 5,
address settled
Make a person key using the
address as it came in
MOVED = Y?
Make a second person key
using the new address
CLIENT_DNM = Y?
Is either key on the
client's do-not-mail file?
A
A
Drop.
REASON = SC
N
A
Is either key on
HOUSE_DNM?
Drop.
REASON = SH
N
Put the record in the work file
for duplicates
To sheet 4,
L-150, next record
N
Yes
Yes
No
No
No
Yes
Yes
No
L-300
L-310
L-315
L-320
L-330
L-335
L-340
L-345
L-350

--- page 7 of 9 ---
LISTPREP: duplicates
Drawn
N. Pruitt, 11/19/2026
Rev
1
Sheet
7 of 9
Reading the group
Look at the whole group before L-450. One
first name that differs puts the household
name on.
First names compare the way the keys do:
capitals, no spaces or punctuation.
A group can be one record. It is kept and
its name line stays.
Symbols
Start or end
Step the computer does
Routine with its own chart,
or other software
Decision, one question
Read or write a file
Step a person does
Goes to same letter on this
sheet
Goes to another sheet or
chart
From sheet 4, L-160,
no more records
DEDUPE = N?
C
DEDUPE = H?
Make a household key for
each record in the work file
Make a person key
for each record in
the work file
Sort by key, then:
1. place in LIST_ORDER, best first
2. LAST_DATE, latest first, blank last
3. SEQ, lowest first
A
A
Take the next group of records
with the same key
D
Was there one?
C
Keep the first record in the group
Is there more than one
record in the group?
D
Drop the others. REASON = DU.
KEPT_SEQ = SEQ of the one kept
E
E
DEDUPE = H?
D
Do they all have the
same first name?
D
Name line on the one kept =
THE (its LAST) HOUSEHOLD
D
C
Put the records kept in SEQ
order. These are the client
pieces
To sheet 8,
L-470
Yes
No
Yes
No
No
Yes
No
Yes
No
Yes
Yes
No
L-360
L-370
L-375
L-378
L-380
L-390
L-400
L-410
L-420
L-430
L-440
L-450
L-455
L-460

--- page 8 of 9 ---
LISTPREP: seeds, count check and status
Drawn
N. Pruitt, 11/19/2026
Rev
1
Sheet
8 of 9
Count sheet lines
Records in
Foreign, set aside
NN, MV, MU, BA, SC, SH, DU
Total drops
Client pieces, seeds, total
to presort
Foreign + drops + client pieces
Drops not counting DU, as %
of records in, ticket limit
Status, hold reason
Of the client pieces:
MOVED = Y, MOVED = F,
APT = Y, NONAUTO = Y, name
line = SUB_LINE, household
name line (L-455)
L-560 to L-580 run every time: RELEASE, HOLD or ERROR
If both hold reasons apply, the count sheet shows both.
Exactly at the limit or the minimum is not a hold.
Seeds get a name line like any record: LAST, or the company.
Symbols
Start or end
Step the computer does
Routine with its own chart,
or other software
Decision, one question
Read or write a file
Step a person does
Goes to same letter on this
sheet
Goes to another sheet or
chart
From sheet 7,
L-460
Read JOB_seeds.csv
Add seeds after the last client
piece. SEED = Y, CLIENT_ID =
SEED1, SEED2 ... No checks
Count foreign, drops by reason,
client pieces. Total to presort =
client pieces + seeds
Foreign + drops +
client pieces =
records in?
A
Status = ERROR.
No mail file made
C
A
Are drops other than DU
more than HOLD_PCT of
records in?
Hold reason:
Drops over limit
CLASS = FC?
Postal minimum = 500
Postal minimum = 200
Is total to presort under
the postal minimum?
Hold reason:
Under postal minimum
D
D
Any hold
reason?
Status = HOLD
Write
JOB_mail_HOLD.csv
C
Status = RELEASE
Write
JOB_mail.csv
C
C
Write JOB_drops.csv,
in SEQ order
Write JOB_foreign.csv
Write JOB_counts.csv, with
status and any hold reasons
To sheet 9,
L-590
Yes
No
Yes
No
Yes
No
Yes
No
Yes
No
L-470
L-480
L-490
L-500
L-505
L-510
L-515
L-520
L-525
L-528
L-530
L-535
L-540
L-545
L-548
L-550
L-555
L-560
L-570
L-580

--- page 9 of 9 ---
LISTPREP: after the run
Drawn
N. Pruitt, 11/19/2026
Rev
1
Sheet
9 of 9
Running a job again
It starts from the top, checks and all.
Everything from the earlier run is deleted first (L-30),
so an old JOB_mail.csv can't reach presort.
Presort:
Only JOB_mail.csv goes to presort. A HOLD or
ERROR job has no file by that name.
Symbols
Start or end
Step the computer does
Routine with its own chart,
or other software
Decision, one question
Read or write a file
Step a person does
Goes to same letter on this
sheet
Goes to another sheet or
chart
From sheet 8,
L-580
Whoever ran the job prints count
sheet, writes on client and own
name, gives it and drop list to Judy
Status = ERROR?
Status = HOLD?
Judy sends client the drop list,
then calls
Does the client
say OK?
A
Olga finds out why, with
Tyler if it is the program,
and it gets fixed
To sheet 3,
L-10
Judy sends client
the drop list
R
Does the list
itself change?
To INTAKE,
I-20
Judy changes the ticket
To sheet 3,
L-10
A
Judy signs the count sheet
Whoever ran the job renames
JOB_mail_HOLD.csv to
JOB_mail.csv
Whoever ran the job gives
JOB_foreign.csv to Joseph
Same person puts the job, minutes
and name in the list prep log
Olga runs presort software
on JOB_mail.csv
Presorted, ready to print
R
No
Yes
Yes
Yes
No
No
Yes
No
L-590
L-600
L-610
L-620
L-630
L-605
L-615
L-635
L-638
L-640
L-650
L-660
L-670
L-680
```

## LISTPREP\_flowcharts\_rev1.pptx

[Open the file](output/LISTPREP_flowcharts_rev1.pptx) · PowerPoint slides, 77 KB

**Slide 1**

LISTPREP: goals

Drawn

N. Pruitt, 11/19/2026

Rev

1

Sheet

1 of 9

What LISTPREP is for

LISTPREP does the list prep between the address software and the presort software. It takes the addressed list and the options on the job ticket, follows Olga's rules, and makes the mail file, drop list, foreign file and count sheet. Today Olga does this by hand in Excel and is the only one who can. From August 31 to November 9 that was 41 jobs and about 132 hours, 11.5 of them redoing six jobs.

What it covers

What it doesn't cover

Checks before the job starts: options, files, record count, age of the NCOA run  
Foreign records, name lines, moves, bad addresses, do-not-mail, duplicates and seeds  
Every list prep option on the ticket  
The count check, and the status: RELEASE, HOLD or ERROR  
The mail file, drop list, foreign file and count sheet

INTAKE, the address software and the presort software. They stay as they are.  
Keeping up the house do-not-mail list and making the seeds file. Both stay with Olga.  
Calling the client about a HOLD and releasing it (Judy), or stamping foreign pieces (Joseph)  
Catching an option copied wrong from the ticket. If the ticket says household and someone enters individual, LISTPREP can't tell.

How we'll tell in the spring

When. We count every job prepped from March 1 to April 30, 2027. Judy and Martha go over the results the week of May 3. If LISTPREP isn't in use by March 1, the two months start the day it is.  
Normal job. 10,500 records or fewer (this fall's biggest was 10,497), with every file in the folder. Time runs from filling in the options to handing Judy the count sheet and drop list. Waiting on a client, or a rerun the client asked for, doesn't count.

Signed off

Martha Allen

Date

Judy Bryant

Date

| Goal | This fall | It worked if | Where we look |
|---|---|---|---|
| 1. A normal job takes no more than 30 minutes of someone's time | 1.75 to 4.75 hours a job, 2.9 on average, before any redo | Every normal job took 30 minutes or less | List prep log, with time in minutes |
| 2. Anyone in the office can run it | Olga did all 41 jobs | At least three people besides Olga have each run a job without her help | List prep log, with a new "Run by" column |
| 3. The counts always add up | Two jobs were off, by 14 and 206 records | On every job sent to presort, foreign + drops + client pieces = records in, and no job was redone over its counts | Check line on the count sheet in each job jacket; redo hours in the log |
| 4. The client can see why each record was dropped | One client had to ask for a drop list by reason | Every client got a drop list with a reason on every record | List prep log, with a new "Drop list sent" column |
| All four together | 6 of 41 jobs redone, 11.5 hours | No job redone for anything LISTPREP is meant to do or check | Redo hours and "What happened" in the log |

---

**Slide 2**

LISTPREP: system flowchart

Drawn

N. Pruitt, 11/19/2026

Rev

1

Sheet

2 of 9

Who does what

Judy

Opens the ticket. Gets the count sheet and drop list on every job. Calls the client on a HOLD and signs the count sheet.

Whoever runs the job

Fills in the options, starts LISTPREP, hands Judy the results, renames a hold file once Judy has signed.

Olga

Keeps up the house do-not-mail list and makes the seeds file. Runs presort. Finds out why when a job comes out in ERROR.

Joseph

Stamps the foreign pieces by hand.

Client

Sees every dropped record with its reason. On a HOLD, says OK or asks for a change.

ERROR: no mail file is made and nothing goes to presort.   Client wants a change: ticket or list is fixed and the job is run again (sheet 9).Step numbers with I- are on the INTAKE chart, L- on sheets 3 to 9. S- steps are on this sheet only.

Symbols

Start or end

Step the computer does

Routine with its own chart,or other software

Decision, one question

Read or write a file

Step a person does

Goes to same letter on thissheet

Goes to another sheet orchart

Address software(CASS and NCOA)

Whoever runs the job fills inoptions from Judy's ticket

Address software, run on theclient's do-not-mail names

Olga keeps up the housedo-not-mail list

Olga lists house seeds andclient seeds on the ticket

JOB\_addressed.csv

JOB\_options.csv

JOB\_clientDNM.csv(if ticket says Y)

HOUSE\_DNM.csv(shared drive)

JOB\_seeds.csv

Whoever runs thejob starts LISTPREP

LISTPREPChecks the job, appliesOlga's rules, counts,sets the status(sheets 3 to 8)

JOB\_mail.csv(status RELEASE)

JOB\_mail\_HOLD.csv(status HOLD)

JOB\_counts.csv(every run)

JOB\_drops.csv(every run)

JOB\_foreign.csv(every run)

Presort software(Olga runs it, as now)

Whoever ran the job renamesthe hold file JOB\_mail.csv

On HOLD, Judy calls client,signs count sheet if OK

Judy gets both on every job,sends drop list to client

Joseph stamps foreignpieces by hand

I-70

L-10

S-10

S-20

S-30

L-80

L-40

L-145

L-130

L-470

L-20

L-30 to L-580

L-555

L-548

L-580

L-560

L-570

L-680

L-650

L-620 to L-640

L-590 to L-615

L-660

---

**Slide 3**

LISTPREP: start and checks

Drawn

N. Pruitt, 11/19/2026

Rev

1

Sheet

3 of 9

L-50: a blank is not an allowed value. One exception: SUB\_LINEcan be blank when NO\_NAME is D. No options file also stops here.

Symbols

Start or end

Step the computer does

Routine with its own chart,or other software

Decision, one question

Read or write a file

Step a person does

Goes to same letter on thissheet

Goes to another sheet orchart

From INTAKE I-90,or sheet 9

Whoever runs the job fills in orfixes JOB\_options.csv from ticket

Same person starts LISTPREP,types in the job number

Delete every output file leftfrom an earlier run of this job

Read JOB\_options.csv

Is every optionan allowed value?

Are the addressed,house do-not-mail andseeds files there?

A

B

C

D

A

CLIENT\_DNM = Y?

Is JOB\_clientDNM.csvthere?

Read JOB\_addressed.csv,count records in

Is every LIST codein the file onLIST\_ORDER?

Records in =RECORDS on ticket?

Is NCOA\_DATE 95 daysor less beforeMAIL\_DATE?

To sheet 4,L-130

D

C

E

F

C

D

STOP. Say which option is wrong.No files made

STOP. Say which file is missing.No files made

Whoever runs the job fixes it,with Judy if it is the ticket

B

E

F

STOP. Show both counts.No files made

STOP. Show how manydays old NCOA will be.No files made

Olga puts the list backthrough address software

To INTAKE,I-70

Yes

Yes

Yes

Yes

Yes

Yes

Yes

No

No

No

No

No

No

No

L-10

L-20

L-30

L-40

L-50

L-60

L-70

L-75

L-80

L-90

L-100

L-110

L-55

L-65

L-68

L-105

L-115

L-118

---

**Slide 4**

LISTPREP: each record, country and name

Drawn

N. Pruitt, 11/19/2026

Rev

1

Sheet

4 of 9

How a drop works, on this sheet and sheets 5 to 7A record is dropped once, for the first reason it hits, and is then finished.It goes on the drop list as it came in, with its REASON code.KEPT\_SEQ stays blank except on duplicates (L-430).The drop list is written at L-560 and the foreign file at L-570.Person key: see the box on sheet 6. HOUSE\_DNM is used on every job.

Symbols

Start or end

Step the computer does

Routine with its own chart,or other software

Decision, one question

Read or write a file

Step a person does

Goes to same letter on thissheet

Goes to another sheet orchart

From sheet 3,L-110

Read HOUSE\_DNM.csv, make aperson key for each name

CLIENT\_DNM = Y?

Read JOB\_clientDNM.csv,make a key for each name

Read next record fromJOB\_addressed.csv

Was there one?

Keep a copy of the recordas it came in

A

N

To sheet 7,L-360

A

Is COUNTRY blank,US or USA?

Set aside as foreign, as itcame in. Not a drop

N

Is LAST filled in?

Name line = FIRST and LAST

To sheet 5,L-220

P

Is COMPANYfilled in?

Name line = COMPANY.Blank the COMPANY line

P

NO\_NAME = S?

Name line = SUB\_LINE

P

Drop. REASON = NN

N

Yes

Yes

No

No

No

Yes

Yes

No

Yes

No

Yes

No

L-130

L-140

L-145

L-150

L-160

L-170

L-180

L-185

L-190

L-195

L-200

L-205

L-210

L-215

L-218

---

**Slide 5**

LISTPREP: each record, move and address

Drawn

N. Pruitt, 11/19/2026

Rev

1

Sheet

5 of 9

Why G skips the address check (L-235)A new address is already confirmed. The DPV code on the recordis for the old address, so it is not looked at and APT stays blank.

NCOA codesThey are text: 01, not 1. Any other code, or blank,means no move. Leave the record alone.

Symbols

Start or end

Step the computer does

Routine with its own chart,or other software

Decision, one question

Read or write a file

Step a person does

Goes to same letter on thissheet

Goes to another sheet orchart

From sheet 4,name line set

NCOA\_OPT = U?

Is NCOA codeA, 91 or 92?

Is NCOA code01, 02 or 03?

Is NCOA code05, 14 or 19?

A

Is NCOA code one ofA, 91, 92, 01, 02, 03,05, 14, 19?

A

MOVED = F. Keep theclient's address

A

Put the new address in.MOVED = Y

G

Drop. REASON = MV

N

Drop. REASON = MU

N

A

Is DPV Y or S?

G

DPV = D?

APT = Y(apt number missing)

G

BAD\_ADDR = D?

Drop.REASON = BA

N

G

To sheet 6,L-300

N

To sheet 4,L-150

Mail at non-automation rate.NONAUTO = Y

Yes

No

Yes

No

Yes

No

Yes

No

Yes

No

Yes

No

Yes

No

Yes

No

L-220

L-230

L-240

L-250

L-260

L-265

L-235

L-245

L-255

L-270

L-280

L-285

L-290

L-295

L-298

---

**Slide 6**

LISTPREP: each record, do-not-mail

Drawn

N. Pruitt, 11/19/2026

Rev

1

Sheet

6 of 9

How the keys are made

Person keyZIP, ADDR1, ADDR2, name, first nameHousehold key (sheet 7 only)ZIP, ADDR1, ADDR2, nameThe partsZIP is the first five digits.Name is LAST. No LAST: the company. Neither: SUB\_LINE.Use COMPANY as it came in, even if L-205 blanked it.All capitals. Take out spaces and punctuation.Which addressDo-not-mail: as it came in, and the new one if MOVED = Y.Duplicates: only the address we are mailing to.Do-not-mail is always by person, whatever DEDUPE says.The do-not-mail files get the same person key.One match is enough. Client's file first, then ours.

Symbols

Start or end

Step the computer does

Routine with its own chart,or other software

Decision, one question

Read or write a file

Step a person does

Goes to same letter on thissheet

Goes to another sheet orchart

From sheet 5,address settled

Make a person key using theaddress as it came in

MOVED = Y?

Make a second person keyusing the new address

CLIENT\_DNM = Y?

Is either key on theclient's do-not-mail file?

A

A

Drop.REASON = SC

N

A

Is either key onHOUSE\_DNM?

Drop.REASON = SH

N

Put the record in the work filefor duplicates

To sheet 4,L-150, next record

N

Yes

Yes

No

No

No

Yes

Yes

No

L-300

L-310

L-315

L-320

L-330

L-335

L-340

L-345

L-350

---

**Slide 7**

LISTPREP: duplicates

Drawn

N. Pruitt, 11/19/2026

Rev

1

Sheet

7 of 9

Reading the groupLook at the whole group before L-450. Onefirst name that differs puts the householdname on.First names compare the way the keys do:capitals, no spaces or punctuation.A group can be one record. It is kept andits name line stays.

Symbols

Start or end

Step the computer does

Routine with its own chart,or other software

Decision, one question

Read or write a file

Step a person does

Goes to same letter on thissheet

Goes to another sheet orchart

From sheet 4, L-160,no more records

DEDUPE = N?

C

DEDUPE = H?

Make a household key foreach record in the work file

Make a person keyfor each record inthe work file

Sort by key, then:1. place in LIST\_ORDER, best first2. LAST\_DATE, latest first, blank last3. SEQ, lowest first

A

A

Take the next group of recordswith the same key

D

Was there one?

C

Keep the first record in the group

Is there more than onerecord in the group?

D

Drop the others. REASON = DU.KEPT\_SEQ = SEQ of the one kept

E

E

DEDUPE = H?

D

Do they all have thesame first name?

D

Name line on the one kept =THE (its LAST) HOUSEHOLD

D

C

Put the records kept in SEQorder. These are the clientpieces

To sheet 8,L-470

Yes

No

Yes

No

No

Yes

No

Yes

No

Yes

Yes

No

L-360

L-370

L-375

L-378

L-380

L-390

L-400

L-410

L-420

L-430

L-440

L-450

L-455

L-460

---

**Slide 8**

LISTPREP: seeds, count check and status

Drawn

N. Pruitt, 11/19/2026

Rev

1

Sheet

8 of 9

Count sheet linesRecords inForeign, set asideNN, MV, MU, BA, SC, SH, DUTotal dropsClient pieces, seeds, totalto presortForeign + drops + client piecesDrops not counting DU, as %of records in, ticket limitStatus, hold reasonOf the client pieces:MOVED = Y, MOVED = F,APT = Y, NONAUTO = Y, nameline = SUB\_LINE, householdname line (L-455)

L-560 to L-580 run every time: RELEASE, HOLD or ERRORIf both hold reasons apply, the count sheet shows both.Exactly at the limit or the minimum is not a hold.Seeds get a name line like any record: LAST, or the company.

Symbols

Start or end

Step the computer does

Routine with its own chart,or other software

Decision, one question

Read or write a file

Step a person does

Goes to same letter on thissheet

Goes to another sheet orchart

From sheet 7,L-460

Read JOB\_seeds.csv

Add seeds after the last clientpiece. SEED = Y, CLIENT\_ID =SEED1, SEED2 ... No checks

Count foreign, drops by reason,client pieces. Total to presort =client pieces + seeds

Foreign + drops +client pieces =records in?

A

Status = ERROR.No mail file made

C

A

Are drops other than DUmore than HOLD\_PCT ofrecords in?

Hold reason:Drops over limit

CLASS = FC?

Postal minimum = 500

Postal minimum = 200

Is total to presort underthe postal minimum?

Hold reason:Under postal minimum

D

D

Any holdreason?

Status = HOLD

WriteJOB\_mail\_HOLD.csv

C

Status = RELEASE

WriteJOB\_mail.csv

C

C

Write JOB\_drops.csv,in SEQ order

Write JOB\_foreign.csv

Write JOB\_counts.csv, withstatus and any hold reasons

To sheet 9,L-590

Yes

No

Yes

No

Yes

No

Yes

No

Yes

No

L-470

L-480

L-490

L-500

L-505

L-510

L-515

L-520

L-525

L-528

L-530

L-535

L-540

L-545

L-548

L-550

L-555

L-560

L-570

L-580

---

**Slide 9**

LISTPREP: after the run

Drawn

N. Pruitt, 11/19/2026

Rev

1

Sheet

9 of 9

Running a job againIt starts from the top, checks and all.Everything from the earlier run is deleted first (L-30),so an old JOB\_mail.csv can't reach presort.Presort:Only JOB\_mail.csv goes to presort. A HOLD orERROR job has no file by that name.

Symbols

Start or end

Step the computer does

Routine with its own chart,or other software

Decision, one question

Read or write a file

Step a person does

Goes to same letter on thissheet

Goes to another sheet orchart

From sheet 8,L-580

Whoever ran the job prints countsheet, writes on client and ownname, gives it and drop list to Judy

Status = ERROR?

Status = HOLD?

Judy sends client the drop list,then calls

Does the clientsay OK?

A

Olga finds out why, withTyler if it is the program,and it gets fixed

To sheet 3,L-10

Judy sends clientthe drop list

R

Does the listitself change?

To INTAKE,I-20

Judy changes the ticket

To sheet 3,L-10

A

Judy signs the count sheet

Whoever ran the job renamesJOB\_mail\_HOLD.csv toJOB\_mail.csv

Whoever ran the job givesJOB\_foreign.csv to Joseph

Same person puts the job, minutesand name in the list prep log

Olga runs presort softwareon JOB\_mail.csv

Presorted, ready to print

R

No

Yes

Yes

Yes

No

No

Yes

No

L-590

L-600

L-610

L-620

L-630

L-605

L-615

L-635

L-638

L-640

L-650

L-660

L-670

L-680
