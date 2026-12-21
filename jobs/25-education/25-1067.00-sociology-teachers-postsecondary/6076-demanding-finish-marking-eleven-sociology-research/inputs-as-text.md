# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Maldonado\_handover\_2026-03-12.eml

[Open the file](inputs/Maldonado_handover_2026-03-12.eml) · email, 2 KB

```
From: Homer Maldonado <hmaldonado@swanislandlabor.org>
To: Virginia Abebe <vabebe@swanislandlabor.org>
Cc: Adam Carlson <acarlson@swanislandlabor.org>
Date: Thu, 12 Mar 2026 07:48:11 -0700
Subject: SOC 214 Paper 2, where I have got to

Virginia,

As we discussed, I leave this afternoon and will be out of reach until
the second week of April. Here is where Paper 2 stands.

There are eleven papers. I have put marks on four of them (01, 02, 06
and 09) and they are in the mark sheet with my notes. Nobody has seen
them. I went through those four quickly on Wednesday night.

The key is a working copy. A, C and D are run. I did not get to B or E.
I used the Lab 6 recodes so that the key would line up with what the
students have in front of them. The data file and codebook are the
same ones the class used.

We did the elaboration outcomes in week 8, two sessions, with the time
line on the board and examples of each. They had the chance to ask.

I have only leafed through the other seven. 03 looks like a strong one.
07 and 08 have the same three tables, which Coursebox has noticed. 04
has a high figure on the AI-writing check; I have not looked into it.
I have nothing to say about either beyond that.

The class was told grades would be back before the end of term on
March 20. Several of them are waiting on this grade for tuition
reimbursement from their locals, so please do not let it slide.

My thanks to whoever takes it on.

Homer

Homer Maldonado
Instructor, Social Inquiry
Swan Island Labor College
```

## SILC\_Handbook\_Part4\_marking\_and\_honesty.pdf

[Open the file](inputs/SILC_Handbook_Part4_marking_and_honesty.pdf) · PDF, 42 KB

```
--- page 1 of 2 ---
SILC Instructor Handbook, Part 4, rev. September 2025
Page 1
Swan Island Labor College
Instructor Handbook, Part 4: Marking, Feedback and Academic
Honesty
Adopted August 2024; revised September 2025. Approved for transfer credit by Chehalem Valley Community College.
4.1 Marking
Written work is marked by candidate number. The coordinator holds the list that matches numbers to
names and does not release it until marks are final.
Every paper in a set is marked to the same standard. Where a set passes from one instructor to another,
the instructor who finishes it is responsible for all the marks in it.
Our students come from many trades and many countries. Mark what the paper says. Grammar and
idiom count only where they get in the way of the meaning, and only under the writing criterion.
4.2 Lateness
Five points are taken from the total for each calendar day, or part of a day, that a paper is late. An
extension given in writing by the instructor or the coordinator before the deadline moves the deadline.
4.3 Letter grades
93 and above A; 90 to 92 A-; 87 to 89 B+; 83 to 86 B; 80 to 82 B-; 77 to 79 C+; 73 to 76 C; 70 to 72 C-;
60 to 69 D; below 60 F. A course grade below C does not transfer to Chehalem Valley.
4.4 Feedback
Students receive written comments with the mark. Comments are addressed to the student, speak of the
work and not the person, and say what was done well, what cost points and why, and what to do about it
next time. About 150 to 300 words is usual. Other students' papers are not discussed.
Many students at this College are returning to school after years away. Comments should be ones a
person could act on without an appointment.
4.5 Academic honesty
Students may help one another with labs and may run tables together. The paper itself is the student's
own work. Presenting another person's writing as one's own, or making up or altering data or sources, is
a breach.
An instructor with a concern writes to the Academic Director, saying what was found and how another
person could check it. The instructor does not change the mark on account of the concern and does not
raise it with the student. The paper is marked as it stands and the mark is entered as provisional until the
Director has decided. The Director will ordinarily ask the student for drafts and output files and hear from
the student before deciding.
The submission system reports a figure for matching text and a figure for likely machine-written text. Both
are passed to the instructor for information.

--- page 2 of 2 ---
SILC Instructor Handbook, Part 4, rev. September 2025
Page 2
4.6 Release and appeal
The Academic Director releases marks. Until then an instructor may change any mark. A student may
ask for a mark to be reviewed within ten working days of release, and the instructor's written reasons are
then given to the reviewer.
```

## SOC214\_Lab6\_recoding\_and\_tables.pdf

[Open the file](inputs/SOC214_Lab6_recoding_and_tables.pdf) · PDF, 58 KB

```
--- page 1 of 2 ---
SOC 214 Lab 6, Winter 2026
Page 1
SOC 214 Work, Community and Social Inquiry
Lab 6: Recoding, cross-tabulation and the control table
Winter 2026, week 7 (February 17 and 19). H. Maldonado. Software: PSPP 2.0 on the lab machines, or at home.
What you will do
Today you turn a five-point item into two categories, run a table with your own hypothesis in it, and split
that table by a control variable. Save everything. You will use the same steps for Paper 2. Work with a
partner if you like; two people at one machine is fine and you may keep the same output.
1. Get the file open
File > Import Data, choose WPS2025_teaching_extract.csv, comma-separated, variable names in
row 1. Every variable comes in as a number. Keep the codebook beside you: the numbers mean nothing
without it.
2. Recode
We will use TRUST, the neighbor item, as the example. It runs from 1 (strongly disagree) to 5 (strongly
agree). We want low and high. Open a syntax window and type:
RECODE TRUST (1 THRU 3=2) (4 THRU HI=1) INTO TRUST2.
VALUE LABELS TRUST2 1 'High trust' 2 'Low trust'.
RECODE YRSNBHD (5 THRU HI=1) (0 THRU 4=2) INTO LONG.
VALUE LABELS LONG 1 '5 years or more' 2 'Under 5 years'.
FREQUENCIES TRUST2 LONG.
You can do the same to other variables by changing the names and the numbers. Choose your cut so
that each group has enough people in it to say something about.
3. Run the table
The independent variable goes in the rows and the dependent variable in the columns. Ask for row
percentages, so that each category of the independent variable adds to 100, then compare down the
column.
CROSSTABS /TABLES=OWNRENT BY TRUST2
  /CELLS=COUNT ROW
  /STATISTICS=CHISQ GAMMA.
Read three things off the output: the percentage difference, the Pearson chi-square with its degrees of
freedom and significance, and gamma. They answer different questions. Write one sentence for each.
4. Add the control
Put the control variable last. PSPP gives you one table for each of its categories.
CROSSTABS /TABLES=OWNRENT BY TRUST2 BY LONG
  /CELLS=COUNT ROW
  /STATISTICS=CHISQ GAMMA.
Lay the two partial tables next to the original. We take up what the patterns mean in week 8.

--- page 2 of 2 ---
SOC 214 Lab 6, Winter 2026
Page 2
To hand in
Your syntax and output for steps 2 to 4, by Sunday night. Credit or no credit. If you get an error, copy the
red text into your email to me. "It did not work" tells me very little.
```

## SOC214\_Paper2\_assignment\_and\_rubric.docx

[Open the file](inputs/SOC214_Paper2_assignment_and_rubric.docx) · Word document, 38 KB

#### SOC 214 Paper 2: The Three-Variable Paper

Work, Community and Social Inquiry, Winter 2026. Instructor: Homer Maldonado.  
Due Friday, March 6, 2026, 11:59 p.m., through Coursebox, under your candidate number only. 30 percent of the course grade.

Take one relationship between two variables, find out whether it is there, and then find out what happens to it when you hold a third variable constant. Use the Working Portland Survey 2025 teaching extract and write 800 to 1,100 words, not counting tables and references.

##### Choose one pairing

| **Pairing** | **Independent**                                  | **Dependent**                  | **Control**                    |
|-------------|--------------------------------------------------|--------------------------------|--------------------------------|
| **A**       | APPRENT, entered work by apprenticeship          | VOTED, May 2025 local election | UNION, member now              |
| **B**       | UNION, member now                                | JOBSAT, job satisfaction       | SECTOR, public or private      |
| **C**       | SAFETYTR, safety training                        | INJURY, hurt at work           | HAZARD, physical danger        |
| **D**       | OWNRENT, owns or rents home                      | TRUST, trust in neighbors      | YRSNBHD, years in neighborhood |
| **E**       | JOBFIND, acquaintance vs. close friend or family | WAGE, hourly wage              | DEGREE, bachelor's or not      |

##### What the paper must do

- State a hypothesis that says who, what and in which direction, and explain how each idea is measured in the survey.

- Show the original table and the two partial tables, with percentages, numbers of cases, chi-square and gamma. Weighted or unweighted tables are both acceptable; say which you used.

- Say in words what the tables show.

- Name the elaboration outcome (replication, explanation, interpretation, specification or suppression) and argue for it. Say why it is that one and not another.

- Use at least two course authors to say why the relationship might look the way it does. Choose from Burawoy (1979), Coleman (1988), Freeman and Medoff (1984), Granovetter (1973), Hochschild (1983) and Putnam (2000).

- Say what the survey can not tell us.

You may reuse the recodes from Lab 6. Keep your output file until you have your grade; you may be asked for it.

#### Marking rubric (100 points)

For each criterion give one of the five values shown and nothing in between.

[TABLE]

An error is charged once, where it starts. Later steps that follow correctly from it earn their points. A different method that is properly carried out is not an error.

## SOC214\_Paper2\_key\_HM\_working.docx

[Open the file](inputs/SOC214_Paper2_key_HM_working.docx) · Word document, 37 KB

#### SOC 214 Paper 2: marking key (working copy)

HM, March 10, 2026. For my own use while marking. Unweighted, recodes as in Lab 6. Percentages are the first category of the dependent variable.

##### Pairing A. Apprenticeship, voting, union

Row 1 apprenticeship, row 2 none. Percent voted. Drop the 11 who do not remember.

| **Table**         | **Row 1** | **Row 2** | **Difference** | **Chi-square (p)** | **Gamma** | **N** |
|-------------------|-----------|-----------|----------------|--------------------|-----------|-------|
| **All**           | 57.1%     | 42.6%     | +14.6          | 12.46 (p \< .001)  | .29       | 901   |
| **Union members** | 63.0%     | 61.9%     | +1.1           | 0.04 (p = .85)     | .02       | 264   |
| **Not members**   | 38.6%     | 38.4%     | +0.2           | 0.00 (p = .98)     | .00       | 637   |

Both partials go to nothing. EXPLANATION: the original relation is spurious. Union membership is behind both. Locals run the apprenticeships and locals get out the vote. Looking for that word and a reason.

##### Pairing B. Union, job satisfaction, sector

Not run yet.

##### Pairing C. Safety training, injury, hazard

Row 1 training, row 2 none. Percent injured.

| **Table**         | **Row 1** | **Row 2** | **Difference** | **Chi-square (p)** | **Gamma** | **N** |
|-------------------|-----------|-----------|----------------|--------------------|-----------|-------|
| **All**           | 17.1%     | 15.7%     | +1.3           | 0.30 (p = .58)     | .05       | 912   |
| **Hazardous job** | 25.5%     | 38.8%     | -13.2          | 5.40 (p = .020)    | -.30      | 370   |
| **Not hazardous** | 4.2%      | 10.5%     | -6.3           | 6.43 (p = .011)    | -.46      | 542   |

SUPPRESSION. Nothing in the original, training helps in both partials. Dangerous jobs get the training and the injuries. A weak student will stop at table 1.

##### Pairing D. Own or rent, trust, years in neighborhood

Row 1 own, row 2 rent. Percent high trust.

| **Table**           | **Row 1** | **Row 2** | **Difference** | **Chi-square (p)** | **Gamma** | **N** |
|---------------------|-----------|-----------|----------------|--------------------|-----------|-------|
| **All**             | 63.4%     | 53.0%     | +10.4          | 10.19 (p = .001)   | .21       | 912   |
| **5 years or more** | 65.8%     | 51.2%     | +14.6          | 10.01 (p = .002)   | .29       | 500   |
| **Under 5 years**   | 56.4%     | 54.0%     | +2.4           | 0.19 (p = .67)     | .05       | 412   |

SPECIFICATION. Owning goes with trust once people have been around for a while, not among newcomers. Nice result. Putnam on stability, Coleman on closure would both work.

##### Pairing E. Weak ties, wage, degree

Not run yet. JOBFIND 2 vs. 1 only, WAGE cut at \$30.

## SOC214\_Paper2\_marksheet.xlsx

[Open the file](inputs/SOC214_Paper2_marksheet.xlsx) · Excel workbook, 6 KB

**Sheet: Marks**

| SOC 214 Winter 2026, Paper 2 mark sheet |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Entries to date: H. Maldonado, March 11, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Paper | Pairing | 1 Question (10) | 2 Tables (25) | 3 Statistics (15) | 4 Elaboration (30) | 5 Argument (10) | 6 Writing (10) | Subtotal | Late deduction | Total | Letter | Status | Marker notes |
| W26-01 | A | 10 | 25 | 15 | 30 | 8 | 10 | 98 |   |   |   | HM first mark | Beautifully written. Exactly the outcome in the key, and gives a reason. Could say more on Putnam. Best of the ones I have read. |
| W26-02 | A | 8 | 25 | 12 | 8 | 8 | 8 | 69 |   |   |   | HM first mark | Partials go to zero, so the relation is spurious. Had it on the page and then talked himself or herself out of it. Outcome wrong. Also gamma is not '29% more likely.' |
| W26-03 | B |   |   |   |   |   |   |   |   |   |   |   |   |
| W26-04 | B |   |   |   |   |   |   |   |   |   |   |   |   |
| W26-05 | C |   |   |   |   |   |   |   |   |   |   |   |   |
| W26-06 | C | 8 | 25 | 12 | 8 | 5 | 8 | 66 |   |   |   | HM first mark | Gamma missing from the partials. Calls it spurious with a relation sitting in both partials that was not there before. Hochschild is about paid work, not home. One day late, not yet taken off. |
| W26-07 | D |   |   |   |   |   |   |   |   |   |   |   |   |
| W26-08 | D |   |   |   |   |   |   |   |   |   |   |   |   |
| W26-09 | D | 10 | 14 | 15 | 8 | 10 | 8 | 65 |   |   |   | HM first mark | N is 802, should be 912. Percentages do not match key in any table. Outcome should be specification. Careful worker, pity about the tables. |
| W26-10 | E |   |   |   |   |   |   |   |   |   |   |   |   |
| W26-11 | E |   |   |   |   |   |   |   |   |   |   |   |   |

## SOC214\_Paper2\_submission\_log.xlsx

[Open the file](inputs/SOC214_Paper2_submission_log.xlsx) · Excel workbook, 6 KB

**Sheet: Paper 2**

| SOC 214 Winter 2026, Paper 2: Coursebox submission log |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Exported March 11, 2026 by A. Carlson. Deadline March 6, 2026, 11:59 p.m. |   |   |   |   |   |   |   |
| Paper | Pairing | Received | Words | Matching text % | AI-writing % | System flag | Coordinator note |
| W26-01 | A | 2026-03-06 16:22 | 879 | 7 | 12 |   |   |
| W26-02 | A | 2026-03-06 21:05 | 895 | 2 | 3 |   |   |
| W26-03 | B | 2026-03-05 23:48 | 920 | 9 | 18 |   |   |
| W26-04 | B | 2026-03-06 06:14 | 1016 | 4 | 71 | AI-writing: high |   |
| W26-05 | C | 2026-03-06 22:31 | 952 | 5 | 6 |   |   |
| W26-06 | C | 2026-03-07 19:40 | 825 | 3 | 2 |   | No extension requested. |
| W26-07 | D | 2026-03-06 20:17 | 938 | 24 | 9 | Tables 1-3 match W26-08 |   |
| W26-08 | D | 2026-03-09 12:52 | 841 | 26 | 1 | Tables 1-3 match W26-07 | Extension to March 9 given by A. Carlson on March 4 (moving house). |
| W26-09 | D | 2026-03-06 17:36 | 938 | 6 | 4 |   |   |
| W26-10 | E | 2026-03-06 23:51 | 956 | 3 | 0 |   |   |
| W26-11 | E | 2026-03-06 23:20 | 964 | 5 | 3 |   |   |

## SOC214\_Paper2\_submissions.pdf

[Open the file](inputs/SOC214_Paper2_submissions.pdf) · PDF, 246 KB

```
--- page 1 of 31 ---
Candidate W26-01
SOC 214, Paper 2
Who Turns Out? Apprenticeship, Union Membership and the May 2025
Ballot
Anyone who has spent time around the building trades has heard the claim that
apprenticeship makes citizens as well as journeymen. The classroom hours, the shared hardship
of the first years and the rituals of turning out are supposed to leave a person with a stake in
something larger than a paycheck. This paper asks whether the claim survives contact with
evidence. Using the Working Portland Survey 2025, I test whether workers who entered their
first full-time job through a registered apprenticeship are more likely than other workers to have
voted in the May 2025 local election, and I then ask what becomes of that relationship when
union membership is held constant.
Hypothesis and measures
My hypothesis is that, among employed adults in the Portland area, those who came to work
through an apprenticeship will be more likely to have voted in May 2025 than those who did not.
The independent variable is APPRENT, which records whether the respondent entered the first
full-time job through a registered apprenticeship (1 = yes, 2 = no). The dependent variable is
VOTED, a self-report of having cast a ballot in the May 2025 local election (1 = yes, 2 = no). I
treat voting as an indicator of civic participation in the narrow, electoral sense. The control
variable is UNION, current membership in a union or employee association. Eleven respondents
could not remember whether they had voted and were excluded, leaving 901 cases. All tables are
unweighted.
The original relationship
Table 1. Voting in May 2025 by route into first full-time job
Voted
Did not vote
n
Came in by apprenticeship
57.1%
42.9%
182
Did not
42.6%
57.4%
719
Chi-square = 12.46, df = 1, p < .001; gamma = .29. N = 901.
Table 1 supports the hypothesis. Of the workers who came in through an apprenticeship,
57.1 percent voted, against 42.6 percent of those who did not, a difference of 14.6 percentage
points. A chi-square of 12.46 would be produced by chance fewer than once in a thousand
samples if the two variables were unrelated in the population. Gamma, at .29, indicates an
association of moderate strength: knowing how a person came into work reduces our errors in
predicting the ordering on voting by a little under a third. On this evidence alone one might be
tempted to recommend apprenticeship as a school for democracy.
W26-01   SOC 214 Paper 2
1

--- page 2 of 31 ---
Introducing the control
Table 2. Voting by route into work, current union members
Voted
Did not vote
n
Came in by apprenticeship
63.0%
37.0%
138
Did not
61.9%
38.1%
126
Chi-square = 0.04, df = 1, p = .85; gamma = .02. N = 264.
Table 3. Voting by route into work, non-members
Voted
Did not vote
n
Came in by apprenticeship
38.6%
61.4%
44
Did not
38.4%
61.6%
593
Chi-square = 0.00, df = 1, p = .98; gamma = .00. N = 637.
Tables 2 and 3 tell a very different story. Among union members, 63.0 percent of former
apprentices voted and so did 61.9 percent of those who had never been apprentices. Among
non-members the figures are 38.6 and 38.4 percent. Neither chi-square approaches significance,
and both gammas are effectively zero. The relationship that looked so persuasive in Table 1 has
not been weakened; it has vanished. What separates voters from non-voters in these tables is the
line between the tables and not the line within them: about six in ten members voted, and fewer
than four in ten of everyone else.
The elaboration outcome is therefore explanation. The original relationship is spurious, the
product of a third variable that stands behind both of the others. Union membership is that
variable. Locals sponsor apprenticeship programs, and the people who gain a place in them are
overwhelmingly people already connected to the union. The same locals run phone banks, mail
endorsements and remind members of the ballot deadline. Membership thus yields apprentices on
one side and voters on the other, and the two appear to be related only because they share a
source. Remove that source and nothing is left for apprenticeship to do.
I considered whether this might instead be a case of interpretation, in which the control
variable lies between cause and effect. I reject that reading. Interpretation would require that
apprenticeship come first and membership follow from it, and in the organized trades the order
runs the other way: it is the local that opens the door to the apprenticeship. The apprentice votes
because he or she is a union member, and would have voted just as readily without ever having
been an apprentice.
W26-01   SOC 214 Paper 2
2

--- page 3 of 31 ---
Discussion
The finding sits comfortably with two of our course authors. Putnam (2000) argues that
participation in public life depends upon social capital, the networks and norms of reciprocity that
make cooperation possible. The union local is a fine example of what he calls bridging capital:
the dense, inward-looking loyalty that forms among people who share a trade, a hall and often a
family history. It is precisely because members of a local are so much alike, and know one
another so well, that a request to vote carries weight. Freeman and Medoff (1984) would add that
the union is an institution of collective voice. A member who has learned to speak through a
contract committee has already learned the habit that the ballot requires.
Two limits should be noted. Voting is self-reported, and surveys consistently find more
voters than election offices do, although there is no obvious reason to think that apprentices
exaggerate more than others. The survey is also a single cross-section, and the control is a simple
division into members and non-members which says nothing about how active a member is. A
steward and a person who has never attended a meeting are counted alike.
Within those limits the conclusion is plain. Apprenticeship does not make voters. Unions do,
and they happen also to make apprentices. A college such as ours, which teaches both, should be
careful not to credit the classroom with what belongs to the hall.
References
Freeman, R. B., & Medoff, J. L. (1984). What do unions do? Basic Books.
Putnam, R. D. (2000). Bowling alone: The collapse and revival of American community. Simon &
Schuster.
Working Portland Survey. (2025). Teaching extract and codebook.
W26-01   SOC 214 Paper 2
3

--- page 4 of 31 ---
Candidate W26-02
SOC 214, Paper 2
Apprenticeship and voting
I went through an apprenticeship myself (sheet metal) so I picked pairing A. My hypothesis is that
workers who came in by an apprenticeship are more likely to vote in a local election then workers
who did not. The independent variable is APPRENT, the dependent variable is VOTED and the
control is UNION. I did not use the weight.
First table
Table 1: Apprenticeship and voting
Voted
Did not vote
n
Apprentice
57.1%
42.9%
182
Not apprentice
42.6%
57.4%
719
Chi-square = 12.46, df = 1, p < .001; gamma = .29. N = 901.
Table 1 shows 57.1% of the apprentices voted and 42.6% of the others, so there is a 14.6 point
difference in the direction I said. The chi square is 12.46 with 1 degree of freedom and p is less
than .001 so it is very unlikely to be just the luck of the sample. The gamma is .29, which means
that being an apprentice makes a person 29% more likely to vote. I left out 11 people who said
they did not remember if they voted.
Tables with the control
Table 2: Union members only
Voted
Did not vote
n
Apprentice
63.0%
37.0%
138
Not apprentice
61.9%
38.1%
126
Chi-square = 0.04, df = 1, p = .85; gamma = .02. N = 264.
Table 3: Not union members
Voted
Did not vote
n
Apprentice
38.6%
61.4%
44
Not apprentice
38.4%
61.6%
593
Chi-square = 0.00, df = 1, p = .98; gamma = .00. N = 637.
When I split it by union the difference goes away. In the union it is 63.0% and 61.9%. Out of the
union it is 38.6% and 38.4%. That is 1.1 points and 0.2 points. The gammas are .02 and .00 and
neither chi square is anywhere near significant. So once you know if somebody is in a union,
knowing if they were an apprentice does not tell you anything more about if they voted.
W26-02   SOC 214 Paper 2
1

--- page 5 of 31 ---
What kind of outcome is it
At first I wrote down that this is spurious, because the relationship is gone. But then I thought about
it on the bus and I do not think that is right. The numbers look exactly the same if it is explanation
or if it is interpretation. In both of them the partial tables go to zero. The tables can not tell you
which one, you have to know what order things happened in.
For it to be spurious, being in the union would have to come first and cause a person to be an
apprentice and also cause them to vote. But the survey asks about the apprenticeship as the way
you got into your FIRST full time job, and it asks if you are in a union NOW. So the apprenticeship
is earlier for mostly everybody. To be sure I looked at the two year questions, APPRYR and
UNIONYR. There are 140 people who were apprentices and are in the union now. Not one of them
first joined a union before the year the apprenticeship started. 30 joined the same year and 110
joined some year after. That is how it was for me to, I got my book after I was indentured and not
before.
So union membership is in the middle. The apprenticeship gets people into the union, and being in
the union gets people to vote. The outcome is interpretation. This is different from spurious
because the apprenticeship still matters. It just matters by way of the union. 140 of the 184
apprentices in the survey are in a union now (76%), and only 128 of the 728 others (18%). If an
apprenticeship did not lead to a union card, like some of the non union programs, I would not
expect it to do anything for voting, and that is what Table 3 shows. The 44 apprentices who are not
in a union vote about the same as everybody else who is not in a union.
Why would this happen
Putnam (2000) says people take part more when they are connected to other people in groups,
and that when people drop out of groups they also drop out of voting and other things. A union
local is one of those groups. At my local there is a table with voter cards at the meeting and people
ask you if you sent yours in. Nobody asked me that at the non union shop I was at before.
Freeman and Medoff (1984) say that a union gives workers a voice, so they can try to change
something in place of quitting. I think voting is the same kind of thing as voice but outside of work.
This fits with what is in the tables because it is the members who vote more, weather they were
apprentices or not.
Problems with my paper
This is one survey at one time so I can not prove that the union caused the voting. It could be that
people who like to be involved stay in the union and also vote. The year questions help with the
order for the apprenticeship and the union but they do not help with that. Also the 44 people in
Table 3 is a small group so the 38.6% could be off by quite a bit. And people might say they voted
when they did not.
Also I did not look at age. Older people vote more, and I do not know if the apprentices in the
survey are older than the others. I would want to check that next.
W26-02   SOC 214 Paper 2
2

--- page 6 of 31 ---
Conclusion
My hypothesis was supported in the first table. Then the control showed how it works. Apprentices
vote more because most of them end up in a union and people in a union vote more. If somebody
only read that the relationship went to zero they might say apprenticeship does not do anything,
but I think that would be the wrong lesson. It does something, the union is how.
Sources
Freeman, Richard and James Medoff. 1984. What Do Unions Do? Basic Books.
Putnam, Robert. 2000. Bowling Alone. Simon and Schuster.
Working Portland Survey 2025 codebook.
W26-02   SOC 214 Paper 2
3

--- page 7 of 31 ---
Candidate W26-03
SOC 214, Paper 2
The Disappearing Discontent: Union Membership, Sector and Job
Satisfaction
It is one of the odder regularities in the study of work that union members, who on average earn
more, enjoy better benefits and are harder to fire, tell interviewers that they like their jobs less. For a
student at a labor college the finding is more than a curiosity. If unions make people unhappy at work,
organizers ought to know it; if they do not, they ought to be able to say why the surveys seem to say so.
This paper uses the Working Portland Survey 2025 to see whether the pattern appears among
Portland-area workers, and whether it has anything to do with unions at all.
Hypothesis and measurement
I hypothesize that current union members will be less likely than non-members to report being
satisfied with their jobs. Membership is measured by UNION (1 = member of a union or employee
association, 2 = not a member). Satisfaction is measured by JOBSAT, which asks, "All in all, how
satisfied are you with the work you do?" and offers four answers, from very satisfied (1) to very
dissatisfied (4). I combined the first two answers as "satisfied" and the last two as "dissatisfied." Five
respondents who answered "don't know" were dropped, leaving 907. The control variable is SECTOR,
coded 1 for public and 2 for private employment. I chose to work with unweighted data throughout.
The choice of control follows from a suspicion. Public employment is far more heavily organized
than private employment, and public jobs carry frustrations of their own: thin budgets, political
oversight, a public that is not always grateful. Hochschild (1983) showed how wearing it can be to
manage one's feelings for pay in front of passengers or debtors, and a great deal of public work, from
the library desk to the bus, is of that kind. Members might be less satisfied because of where they
work and not because of the card they carry.
The bivariate relationship
Table 1. Job satisfaction by union membership (row percentages)
Satisfied
Dissatisfied
n
Union member
69.5%
30.5%
266
Non-member
77.4%
22.6%
641
Chi-square = 6.16, df = 1, p = .013; gamma = -.20. N = 907.
As Table 1 shows, the familiar pattern is present in Portland. Some 69.5 percent of members
describe themselves as satisfied, compared with 77.4 percent of non-members, a gap of 7.8 percentage
points. With a chi-square of 6.16 the relationship is significant beyond the .05 level. It is not a strong
one. Gamma is -.20, the negative sign in this coding reflecting lower satisfaction among members, and
large majorities in both groups like their work. Still, the hypothesis is supported, and were the
analysis to stop here we should have to report that union membership goes with discontent.
Controlling for sector
W26-03   SOC 214 Paper 2
1

--- page 8 of 31 ---
Table 2. Job satisfaction by union membership, public sector
Satisfied
Dissatisfied
n
Union member
69.3%
30.7%
127
Non-member
77.3%
22.7%
110
Chi-square = 1.90, df = 1, p = .17; gamma = -.20. N = 237.
Table 3. Job satisfaction by union membership, private sector
Satisfied
Dissatisfied
n
Union member
69.8%
30.2%
139
Non-member
77.4%
22.6%
531
Chi-square = 3.49, df = 1, p = .062; gamma = -.19. N = 670.
The analysis should not stop here. Table 2 presents the relationship for public employees alone.
The chi-square is 1.90 and the probability .17, far outside any conventional threshold. Table 3 repeats
the exercise for private employees, and again the relationship fails to reach significance (chi-square =
3.49, p = .06). Within neither sector, then, is there a statistically significant relationship between
belonging to a union and being dissatisfied with one's work.
This is the decisive result. A relationship that was significant in the sample as a whole is
significant in neither of its halves. When sector is held constant, the association between membership
and satisfaction disappears. In the vocabulary of elaboration, this is explanation: the original
relationship was spurious, and the variable responsible is the sector in which people work. Sector
plainly comes first. People take a job with the county or with a contractor, and membership follows
from what is, or is not, organized there. More than half of the public employees in the sample are
members (54 percent), as against 21 percent of private employees. Members are dissatisfied because
they are disproportionately public servants, and public service is hard.
It might be objected that the percentages in Tables 2 and 3 still show members somewhat behind.
But percentages drawn from a sample always differ a little, and it is the purpose of a significance test
to tell us which differences deserve our attention. Neither of these does. To go on speaking of a union
effect on the strength of two non-significant differences would be to mistake noise for signal.
Discussion
The finding bears on a long argument. Freeman and Medoff (1984) took the lower satisfaction of
union members seriously and offered an ingenious account of it. The union gives workers a collective
voice as an alternative to exit; members who are unhappy stay and complain where others would
leave, and they learn, through bargaining, to name what is wrong. Their reported dissatisfaction is
thus partly a sign that voice is working. It is an attractive theory, but on the Portland evidence there
may be nothing for it to explain. Once like is compared with like, members and non-members are
indistinguishable.
Some caution is in order. The survey was taken at one point in time and cannot follow workers as
they join or leave unions. Sector is a blunt instrument, for a school custodian and a budget analyst are
W26-03   SOC 214 Paper 2
2

--- page 9 of 31 ---
both public employees, and a fuller study would control for occupation and for wage. The survey also
drew extra cases from union households, so the overall level of membership in these tables should not
be taken as an estimate for the region. None of these considerations, however, gives reason to doubt
the central result.
For those of us who work in the labor movement the conclusion is an encouraging one. The
unhappy union member turns out to be an unhappy public employee. The remedy lies in
better-funded public services and not in any apology for the union.
References
Freeman, R. B., & Medoff, J. L. (1984). What do unions do? New York: Basic Books.
Hochschild, A. R. (1983). The managed heart: Commercialization of human feeling. Berkeley: University of
California Press.
Working Portland Survey. (2025). Codebook to the teaching extract.
W26-03   SOC 214 Paper 2
3

--- page 10 of 31 ---
Candidate W26-04
SOC 214, Paper 2
Union Membership and Job Satisfaction in Portland
1. The question
In this paper I study union membership and job satisfaction. I work in the laundry of a hospital. I
am a member of the union. In my department the members complain very much, but they do
not leave. So I was interested to see if this is true also for other workers.
My hypothesis is that workers who are union members are less satisfied with the job than
workers who are not members. The unit is the employed adult in the survey. The independent
variable is UNION (1 is member now, 2 is not member). The dependent variable is JOBSAT. The
question is "All in all, how satisfied are you with the work you do?" The answer 1 is very satisfied
and the answer 4 is very dissatisfied. So a high number is a low satisfaction. This is important for
reading gamma. The control variable is SECTOR (1 is public, 2 is private).
I kept all four answers of JOBSAT. I did not combine them, because very satisfied and somewhat
satisfied are not the same thing. Five persons answered "don't know" and I took them out. There
are 907 persons in the table. I did not use the weight.
2. The first table
Table 1. Union membership and job satisfaction, all workers
Very sat.
Somewhat sat.
A little dissat.
Very dissat.
n
Member
25.6%
44.0%
20.7%
9.8%
266
Not member
33.7%
43.7%
15.8%
6.9%
641
Chi-square = 8.68, df = 3, p = .034; gamma = -.17. N = 907.

… (the rest is in the original file)
```

## WPS2025\_codebook.pdf

[Open the file](inputs/WPS2025_codebook.pdf) · PDF, 46 KB

```
--- page 1 of 4 ---
WPS 2025 teaching extract, codebook v1.2
Page 1
Working Portland Survey 2025
Codebook to the teaching extract (version 1.2, November 2025)
The Working Portland Survey (WPS) interviewed employed adults aged 18 and over in Multnomah,
Washington and Clackamas counties between August 25 and October 19, 2025, by telephone and web.
The teaching extract holds 912 completed interviews, each with a case number and 21 variables.
Identifying information has been removed and case numbers reassigned.
Sample and weight
Interviews came from two sources: an area probability sample of households, and a supplementary
sample drawn from lists of union households so that there would be enough members to study. Union
members are therefore a larger share of the file (29 percent) than of the workforce.
WTPOP adjusts for the supplementary sample, for household size and for nonresponse by county. Each
value is the number of employed adults that the case represents. WTPOP sums to 948,600, the
estimated number of employed adults in the population covered by the survey.
Variables without categories
Name
Contents
Range
CASEID
Case number
1001 to 2289
WTPOP
Population weight, see above
138.99 to 2658.02
AGE
Age in years at interview
19 to 74
APPRYR
Q8. Year that apprenticeship began (0 = not asked, no apprenticeship)
1969 to 2023
UNIONYR
Q12. In what year did you first join this or any other union or association? (0 =
not asked, not now a member)
1970 to 2025
YRSNBHD
Q32. Full years lived in present neighborhood (0 = less than one)
0 to 41
Variables with categories
Frequencies are unweighted.
FRAME   Sample source
Code
Label
n
1
Area probability sample
743
2
Union household list sample
169
COUNTY   County of residence
Code
Label
n
1
Multnomah
522
2
Washington
202
3
Clackamas
188

--- page 2 of 4 ---
WPS 2025 teaching extract, codebook v1.2
Page 2
GENDER   Gender, as given by respondent
Code
Label
n
1
Woman
439
2
Man
457
3
Nonbinary or another gender
16
DEGREE   Highest level of schooling completed
Code
Label
n
1
High school, GED or less
249
2
Some college, certificate or associate degree
324
3
Bachelor's degree or more
339
APPRENT   Q7. Think back to your first full-time job. Did you enter it through a registered apprenticeship?
Code
Label
n
1
Yes
184
2
No
728
UNION   Q11. Are you now a member of a labor union or an employee association similar to a union?
Code
Label
n
1
Yes, member
268
2
No
644
SECTOR   Q13. Is your main job with a government or public agency, or with a private employer?
Code
Label
n
1
Public
238
2
Private, including nonprofit and self-employed
674
JOBFIND   Q15. How did you first hear about the job you have now?
Code
Label
n
1
From a close friend or family member
221
2
From an acquaintance or former co-worker
210
3
Advertisement or online posting
338
4
Agency, hiring hall or other
143
WAGE   Q18. Usual hourly wage, before taxes, main job (salaried converted)
Code
Label
n
1
Under $18
96
2
$18 to $22.99
194
3
$23 to $29.99
247
4
$30 to $39.99
231
5
$40 or more
122
9
Refused
22

--- page 3 of 4 ---
WPS 2025 teaching extract, codebook v1.2
Page 3
JOBSAT   Q20. All in all, how satisfied are you with the work you do?
Code
Label
n
1
Very satisfied
284
2
Somewhat satisfied
397
3
A little dissatisfied
156
4
Very dissatisfied
70
8
Don't know
5
HAZARD   Q22. Does your main job regularly involve heavy machinery, heights, chemicals, heavy lifting or
other physical danger?
Code
Label
n
1
Yes
370
2
No
542
SAFETYTR   Q23. In the last 12 months, have you had two hours or more of paid safety training?
Code
Label
n
1
Yes
480
2
No
432
INJURY   Q24. In the last 12 months, have you been hurt at work badly enough to need more than first aid?
Code
Label
n
1
Yes
150
2
No
762
OWNRENT   Q31. Do you own or rent the place where you live?
Code
Label
n
1
Own or buying
440
2
Rent
472
TRUST   Q34. "Most of the people who live on my block or in my building can be trusted."
Code
Label
n
1
Strongly disagree
74
2
Disagree
124
3
Neither
185
4
Agree
275
5
Strongly agree
144
8
Don't know them well enough to say
104
9
Refused
6
VOTED   Q40. Did you vote in the local election held in May 2025?
Code
Label
n
1
Yes
410
2
No
491
8
Don't remember
11

--- page 4 of 4 ---
WPS 2025 teaching extract, codebook v1.2
Page 4
Use
For teaching only. Results should be cited as "Working Portland Survey 2025, teaching extract."
Questions that begin "In the last 12 months" refer to the year before the interview. Field notes and the full
questionnaire are kept at the College office.
```

## WPS2025\_teaching\_extract.csv

[Open the file](inputs/WPS2025_teaching_extract.csv) · CSV table, 49 KB

| CASEID | FRAME | COUNTY | WTPOP | AGE | GENDER | DEGREE | APPRENT | APPRYR | UNION | UNIONYR | SECTOR | JOBFIND | WAGE | JOBSAT | HAZARD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1001 | 1 | 1 | 1558.85 | 23 | 1 | 1 | 2 | 0 | 2 | 0 | 1 | 1 | 2 | 2 | 1 |
| 1002 | 1 | 1 | 2275.26 | 34 | 1 | 3 | 2 | 0 | 2 | 0 | 2 | 2 | 2 | 2 | 1 |
| 1003 | 1 | 2 | 707.24 | 35 | 1 | 3 | 2 | 0 | 1 | 2009 | 2 | 3 | 4 | 1 | 1 |
| 1004 | 1 | 1 | 1234.2 | 40 | 1 | 3 | 2 | 0 | 2 | 0 | 2 | 3 | 4 | 2 | 2 |
| 1005 | 1 | 3 | 966.04 | 52 | 1 | 1 | 2 | 0 | 2 | 0 | 1 | 1 | 4 | 2 | 2 |
| 1006 | 1 | 3 | 1127.38 | 36 | 2 | 3 | 2 | 0 | 2 | 0 | 2 | 1 | 2 | 3 | 1 |
| 1010 | 1 | 1 | 1001.23 | 43 | 2 | 3 | 2 | 0 | 2 | 0 | 2 | 4 | 3 | 1 | 1 |
| 1013 | 1 | 2 | 1322.32 | 38 | 2 | 3 | 2 | 0 | 2 | 0 | 2 | 2 | 2 | 1 | 2 |
| 1014 | 1 | 2 | 994.44 | 38 | 2 | 2 | 2 | 0 | 2 | 0 | 2 | 1 | 3 | 1 | 1 |
| 1016 | 1 | 2 | 1673.09 | 19 | 2 | 3 | 1 | 2023 | 2 | 0 | 1 | 2 | 2 | 1 | 2 |
| 1017 | 1 | 2 | 1001.04 | 19 | 1 | 1 | 2 | 0 | 2 | 0 | 2 | 1 | 3 | 2 | 2 |
| 1018 | 1 | 1 | 711.82 | 54 | 2 | 3 | 1 | 1993 | 2 | 0 | 2 | 3 | 3 | 2 | 1 |
| 1019 | 1 | 1 | 1031.1 | 41 | 1 | 3 | 2 | 0 | 2 | 0 | 2 | 3 | 5 | 2 | 2 |
| 1020 | 1 | 2 | 1650.09 | 44 | 1 | 2 | 2 | 0 | 2 | 0 | 2 | 2 | 3 | 1 | 1 |
| 1021 | 1 | 1 | 1181.54 | 35 | 1 | 2 | 1 | 2012 | 1 | 2015 | 2 | 3 | 3 | 1 | 1 |
| 1022 | 1 | 1 | 1787.33 | 51 | 1 | 2 | 2 | 0 | 2 | 0 | 2 | 2 | 3 | 2 | 2 |
| 1023 | 1 | 1 | 1048.14 | 56 | 2 | 1 | 2 | 0 | 2 | 0 | 2 | 1 | 5 | 3 | 2 |
| 1024 | 2 | 2 | 285.95 | 51 | 2 | 2 | 2 | 0 | 1 | 2013 | 1 | 4 | 3 | 3 | 1 |
| 1025 | 1 | 1 | 1025.57 | 51 | 2 | 1 | 2 | 0 | 2 | 0 | 2 | 3 | 3 | 2 | 1 |
| 1028 | 1 | 1 | 1225.14 | 42 | 1 | 1 | 2 | 0 | 2 | 0 | 2 | 3 | 3 | 1 | 1 |
| 1032 | 1 | 2 | 1563.53 | 34 | 1 | 2 | 2 | 0 | 2 | 0 | 2 | 4 | 2 | 4 | 2 |
| 1033 | 1 | 1 | 1121.11 | 50 | 1 | 2 | 2 | 0 | 2 | 0 | 2 | 4 | 4 | 2 | 2 |
| 1034 | 1 | 3 | 731.0 | 20 | 2 | 3 | 2 | 0 | 2 | 0 | 2 | 1 | 4 | 2 | 2 |
| 1035 | 2 | 2 | 265.78 | 45 | 2 | 1 | 2 | 0 | 1 | 2013 | 1 | 4 | 4 | 2 | 2 |
| 1037 | 2 | 1 | 335.6 | 47 | 2 | 2 | 2 | 0 | 1 | 2003 | 2 | 2 | 4 | 2 | 2 |
| 1039 | 1 | 3 | 902.87 | 32 | 2 | 2 | 2 | 0 | 2 | 0 | 2 | 2 | 2 | 2 | 1 |
| 1040 | 2 | 3 | 419.85 | 43 | 2 | 3 | 1 | 2002 | 1 | 2002 | 1 | 4 | 4 | 2 | 2 |
| 1041 | 2 | 1 | 502.41 | 40 | 2 | 2 | 2 | 0 | 1 | 2025 | 2 | 3 | 3 | 2 | 1 |
| 1043 | 1 | 1 | 1234.64 | 35 | 2 | 3 | 2 | 0 | 1 | 2013 | 1 | 3 | 4 | 1 | 1 |
| 1044 | 2 | 1 | 203.27 | 44 | 1 | 1 | 1 | 2006 | 1 | 2009 | 2 | 4 | 3 | 2 | 1 |
| 1046 | 1 | 2 | 1322.74 | 19 | 2 | 1 | 2 | 0 | 2 | 0 | 2 | 3 | 3 | 1 | 2 |
| 1047 | 1 | 1 | 739.64 | 37 | 1 | 1 | 2 | 0 | 2 | 0 | 2 | 4 | 4 | 1 | 2 |
| 1048 | 1 | 3 | 1200.0 | 36 | 1 | 2 | 2 | 0 | 2 | 0 | 1 | 1 | 5 | 1 | 2 |
| 1049 | 1 | 1 | 1534.63 | 46 | 2 | 1 | 2 | 0 | 2 | 0 | 2 | 3 | 3 | 1 | 2 |
| 1050 | 1 | 1 | 975.93 | 46 | 1 | 3 | 2 | 0 | 2 | 0 | 2 | 3 | 4 | 4 | 2 |
| 1051 | 1 | 1 | 736.45 | 19 | 1 | 3 | 2 | 0 | 2 | 0 | 2 | 3 | 3 | 2 | 1 |
| 1052 | 1 | 1 | 1623.53 | 38 | 1 | 2 | 2 | 0 | 2 | 0 | 2 | 4 | 2 | 1 | 2 |
| 1055 | 2 | 2 | 347.0 | 53 | 1 | 2 | 2 | 0 | 1 | 2023 | 2 | 1 | 3 | 2 | 2 |
| 1058 | 1 | 1 | 819.7 | 40 | 1 | 2 | 2 | 0 | 2 | 0 | 2 | 4 | 1 | 4 | 1 |
| 1060 | 1 | 1 | 773.6 | 45 | 2 | 3 | 1 | 2001 | 1 | 2002 | 2 | 1 | 4 | 2 | 2 |
| 1062 | 1 | 1 | 1030.84 | 38 | 2 | 3 | 2 | 0 | 2 | 0 | 2 | 3 | 3 | 1 | 2 |
| 1063 | 1 | 1 | 829.66 | 48 | 1 | 2 | 2 | 0 | 2 | 0 | 1 | 3 | 2 | 2 | 2 |
| 1064 | 1 | 1 | 871.63 | 29 | 3 | 3 | 2 | 0 | 2 | 0 | 2 | 2 | 5 | 2 | 2 |
| 1065 | 1 | 3 | 1428.81 | 52 | 1 | 3 | 2 | 0 | 2 | 0 | 1 | 3 | 5 | 4 | 1 |
| 1066 | 1 | 1 | 1855.65 | 49 | 2 | 2 | 2 | 0 | 2 | 0 | 2 | 4 | 2 | 2 | 2 |
| 1068 | 1 | 1 | 1249.1 | 53 | 1 | 3 | 2 | 0 | 1 | 1996 | 1 | 2 | 3 | 1 | 2 |
| 1070 | 1 | 2 | 1131.09 | 49 | 1 | 2 | 2 | 0 | 2 | 0 | 2 | 4 | 4 | 4 | 2 |
| 1071 | 1 | 2 | 1878.75 | 37 | 2 | 3 | 2 | 0 | 2 | 0 | 2 | 3 | 3 | 4 | 1 |
| 1072 | 1 | 1 | 729.92 | 45 | 2 | 2 | 2 | 0 | 2 | 0 | 2 | 1 | 3 | 2 | 1 |
| 1077 | 1 | 1 | 1109.27 | 55 | 2 | 3 | 1 | 1989 | 1 | 1998 | 1 | 2 | 4 | 1 | 1 |
| 1078 | 1 | 1 | 1755.02 | 48 | 2 | 2 | 2 | 0 | 2 | 0 | 2 | 4 | 2 | 2 | 2 |
| 1079 | 1 | 1 | 729.43 | 53 | 1 | 3 | 2 | 0 | 2 | 0 | 2 | 2 | 4 | 1 | 2 |
| 1080 | 1 | 3 | 1272.98 | 53 | 1 | 1 | 1 | 1991 | 2 | 0 | 2 | 1 | 1 | 2 | 2 |
| 1081 | 1 | 1 | 1319.79 | 54 | 2 | 3 | 1 | 1990 | 1 | 1991 | 1 | 3 | 4 | 1 | 2 |
| 1084 | 1 | 1 | 1214.37 | 56 | 1 | 3 | 2 | 0 | 2 | 0 | 1 | 1 | 5 | 4 | 2 |
| 1086 | 1 | 1 | 1526.49 | 27 | 1 | 1 | 2 | 0 | 2 | 0 | 2 | 1 | 4 | 2 | 2 |
| 1088 | 2 | 2 | 380.7 | 34 | 2 | 3 | 1 | 2015 | 1 | 2019 | 2 | 2 | 5 | 2 | 2 |
| 1089 | 1 | 1 | 1006.44 | 26 | 2 | 3 | 2 | 0 | 2 | 0 | 2 | 2 | 2 | 3 | 2 |
| 1090 | 1 | 2 | 1207.89 | 31 | 2 | 3 | 2 | 0 | 2 | 0 | 2 | 1 | 4 | 1 | 2 |

… (853 more rows and more columns in the original file)
