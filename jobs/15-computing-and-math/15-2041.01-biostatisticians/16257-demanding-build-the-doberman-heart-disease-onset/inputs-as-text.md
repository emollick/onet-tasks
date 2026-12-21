# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-04-02\_Willis\_to\_Henry.eml

[Open the file](inputs/2026-04-02_Willis_to_Henry.eml) · email, 2 KB

```
From: Stephen Willis <s.willis@brushcreekregistry.org>
To: Selam Henry <s.henry@brushcreekregistry.org>
Cc: Christine Murphy <c.murphy@brushcreekregistry.org>
Date: Thu, 02 Apr 2026 16:48:00 -0500
Subject: Version 3 of the onset program

Dear Selam,

Thank you for sending me the Board's minute. I am glad the program is to be
rewritten, and I set out below what I hope the new one will take into account.

My one quarrel with the present version is the half-way rule. Most of our dogs
are examined every two years or so, and many less often than that. To say that
the disease began exactly half way between two visits is to claim knowledge we
do not have. A colleague at the veterinary school tells me that there are
standard methods for this, and mentioned Turnbull's estimator and the Weibull
model for interval-censored data. I understand that each dog found affected is
entered with its last clear date and its first affected date, and each dog
never found affected is entered as censored at its last clear examination, and
that the R packages do this in a line or two. That seems to me to be what is
wanted. I am a cardiologist and not a statistician, however, and the choice of
method must rest with the Registry's statistician.

You asked for the clinical facts. The disease does not reverse. It has a long
silent phase in which the dog seems perfectly well and only the echocardiogram
or the Holter shows anything. From the true onset, as distinct from the day we
find it, few dogs live much beyond three years. Males develop it
earlier than females. It is inherited, and I could name several kennels in our
own files where it has struck one generation after another, and others of the
same size that have hardly seen a case.

I should also like the limits to be ones I could defend before a room of
geneticists. Those in Circular 13 seemed to me remarkably tight.

I shall be in Portugal from 11 May until the middle of June and out of reach
for most of it.

With kind regards,

Stephen

Stephen Willis, DVM, DACVIM (Cardiology)
Scientific Adviser, Brush Creek Doberman Heart Registry
```

## Circular\_13\_June\_2025.pdf

[Open the file](inputs/Circular_13_June_2025.pdf) · PDF, 74 KB

```
Circular to Breeders No. 13
June 2025
How many Dobermans develop DCM, and when
This table is drawn from the Registry's records as they stood on 31 March 2025. On that date 3,004 dogs were 
on file, of which 711 had been found to have dilated cardiomyopathy.
Age
All dogs
95% limits
Males
95% limits
Females
95% limits
By 3
2.2%
1.7 to 2.8
2.8%
1.8 to 3.8
1.9%
1.2 to 2.5
By 5
9.5%
8.3 to 10.8
12.4%
10.2 to 14.7
7.8%
6.4 to 9.2
By 7
23.9%
21.8 to 25.9
32.5%
28.7 to 36.2
18.9%
16.6 to 21.3
By 9
41.5%
38.7 to 44.4
51.7%
46.9 to 56.5
35.7%
32.1 to 39.2
By 11
61.0%
56.9 to 65.0
71.1%
64.7 to 77.4
55.4%
50.2 to 60.6
What the figures mean
By the age of 9, 42 in every 100 Dobermans will have DCM. Males are affected more often and earlier than 
females. The figures are much the same as in Circular No. 12.
How they were worked out
Every dog on file was included from its first birthday. Where a dog was found affected, the disease was taken 
to have begun half way between its last clear examination and the one at which it was found. Where a dog 
was already affected at the first examination on file, the age at that examination was used. All other dogs 
were counted up to their last examination. The percentages were then calculated by the product-limit 
(Kaplan-Meier) method, with Greenwood's formula for the limits.
What breeders can do
Please examine every breeding animal each year, and go on doing so after it retires. Please return the 
postcard, whether or not the dog is still being examined. Earlier certificates are welcome at enrollment.
Selam Henry, Statistician
Christine Murphy, Executive Director
Brush Creek Doberman Heart Registry, Kansas City, Missouri    Circular No. 13, June 2025
```

## PR-07\_DCM\_onset\_program.docx

[Open the file](inputs/PR-07_DCM_onset_program.docx) · Word document, 39 KB

DCM onset program, version 3

| **Issue** | **Date**      | **Change**                                                                                      |
|-----------|---------------|-------------------------------------------------------------------------------------------------|
| 1         | 30 March 2026 | First issue, following Board minute 26/11                                                       |
| 2         | 20 April 2026 | Recall list added (Board minute 26/14). Section 6 added at the request of the Chair, Wei Medina |

#### 1 Purpose

1.1 Version 3 replaces onset_v2.py. It produces the onset table for the annual circular to breeders and, from this year, a list of dogs to be offered a free cardiology appointment.

1.2 The method of calculation is not laid down here. It is for the Registry's statistician to choose and to justify.

#### 2 Onset table

2.1 The table answers the question breeders ask: of Dobermans that are alive and free of dilated cardiomyopathy (DCM) on their first birthday, what percentage develop it by age 3, 5, 7, 9 and 11? A dog that dies before the age in question without having developed DCM counts as a dog that did not develop it.

2.2 The age wanted is the age at which the disease began, not the age at which it was found.

2.3 Separate figures are given for males, for females and for all dogs together. Neutered dogs are included with their sex.

2.4 Each percentage is given with 95 percent limits.

2.5 Beside each percentage the table gives the number of dogs known to be clear of DCM at that age while enrolled, that is, dogs already enrolled by that age and found clear at that age or later.

2.6 Where that number is below 50 the percentage and its limits are left blank and the row is marked WITHHELD. All other rows are marked OK.

2.7 The file is onset_table.csv, with fifteen rows and these columns:

| **Column**   | **Content**                            |
|--------------|----------------------------------------|
| group        | ALL, M or F                            |
| age          | 3, 5, 7, 9 or 11                       |
| pct          | percentage to one decimal place        |
| lower, upper | 95 percent limits to one decimal place |
| known_clear  | the number described in 2.5            |
| flag         | OK or WITHHELD                         |

#### 3 Recall list

3.1 The Registry will pay for 40 appointments. A dog may be offered one if it is confirmed alive on the date of the extract, is under ten years old on that date, and has not been found to have DCM. Dogs already found to have it are under a cardiologist's care.

3.2 For each such dog the program works out the probability that it has DCM on the date of the extract, given its sex, its age and its record with the Registry. The male and female figures are to be used for males and females respectively.

3.3 The 40 dogs with the highest probability are listed, highest first. The file is recall_list.csv, with these columns:

| **Column**              | **Content**                                                   |
|-------------------------|---------------------------------------------------------------|
| rank                    | 1 to 40                                                       |
| dog_id, breeder_no, sex | as in dogs.csv                                                |
| age_years               | age on the date of the extract, to one decimal place          |
| last_clear_exam         | date of the last examination at which the dog was found clear |
| prob                    | the probability, as a decimal to three places                 |

#### 4 Running

4.1 The program is run once a year, in April, from the command line, by whoever is in the office. It is given the folder holding the extract and a folder for the output. A new extract has the same three files and the same columns. Nothing in the program should need to be edited from one year to the next.

4.2 It is written in Python (with numpy, scipy and pandas) or in R. A full run finishes within 30 minutes on the office laptop, which has four cores and 16 GB of memory.

4.3 The same extract gives the same output each time.

4.4 If the calculation does not settle on an answer, or the extract cannot be read as expected, the program says so and stops. It does not write a table.

#### 5 Evidence

5.1 Before the program is used, it is to be shown to return the right answer where the right answer is known, on made-up registries that resemble ours. This applies to the limits as well as to the percentages.

#### 6 Comparison with the 2025 circular

6.1 Breeders will set the new table beside last year's. The note that accompanies the program is to say how much of the difference comes from another year of records and how much from each change of method.

Approved: Christine Murphy, Executive Director, 20 April 2026

## Registry\_Data\_Manual\_ed9.pdf

[Open the file](inputs/Registry_Data_Manual_ed9.pdf) · PDF, 61 KB

```
--- page 1 of 3 ---
Registry Data Manual
Brush Creek Doberman Heart Registry, Kansas City, Missouri
Edition 9, 7 April 2026. Prepared by David Gonzales, Registrar
1  The Registry
The Registry opened on 6 February 2012. It holds the heart examinations of Doberman Pinschers belonging to 
breeders and owners in Missouri, Kansas and the neighboring states, and follows every enrolled dog until its 
death. Its purpose is to tell breeders how often, and at what age, the breed develops dilated cardiomyopathy 
(DCM).
An extract is taken on 31 March each year. It consists of three comma-separated files, joined by dog_id.
File
One row for
Rows, 31 March 2026
dogs.csv
each dog enrolled
3,245
exams.csv
each examination result lodged
10,215
status.csv
each dog enrolled
3,245
2  Enrollment
2.1
A dog is enrolled at an examination. The participating veterinarian confirms its identity, examines its 
heart and completes the enrollment form. The enrollment date is the date of that examination, and its 
result is the dog's first entry on a Registry form.
2.2
A dog may be enrolled at any age from twelve months. About two in five are enrolled as young adults, 
before a first litter. The rest come later, when an owner hears of the Registry or a breeder brings in the 
older dogs of a kennel together.
2.3
Route B is enrollment by the breeder or owner. Dogs are accepted whether or not they prove to be 
clear.
2.4
Route C began in October 2018. Cardiology clinics tell us of Dobermans in which they have just found 
DCM, and we invite the owner to enroll the dog. The clinic's examination is entered as the enrollment 
examination.
2.5
At enrollment an owner may hand in certificates from earlier heart examinations. These are entered in 
exams.csv with source CERT and their original dates. They go back as far as the owner has kept them.
3  dogs.csv
Column
Content
dog_id
Registry number, DP- and five digits
date_of_birth
from the pedigree certificate
sex
M, F; MN neutered male, FS spayed female
color
as on the pedigree certificate
breeder_no
the kennel that bred the dog, K and three digits
litter_no
the litter, L and four digits
Registry Data Manual, edition 9    D. Gonzales, Registrar    7 April 2026

--- page 2 of 3 ---
Column
Content
enroll_date
see 2.1
route
B or C, see 2.3 and 2.4
The extract holds dogs from 90 kennels and 1,231 litters. Kennels differ greatly in size: the largest bred 228 of 
the dogs on file and the ten largest between them 43 percent. Most kennels breed within a few lines of their 
own.
4  status.csv
4.1
A postcard goes to every owner each January to March asking whether the dog is alive. Cards go out 
for all dogs, including those found to have DCM and those no longer being examined. Cards not 
returned are followed up by telephone.
status
Meaning
status_date
A
confirmed alive
date of the extract
D
dead
date of death
L
contact lost
last date on which the dog was known to be alive
4.2
Owners report deaths on the card, by telephone or through the veterinarian, and the date is checked 
with the practice. Contact is lost mainly through changes of address and sales. A telephone check of 60 
such owners in 2024 found nothing to suggest that their dogs fared differently from the rest.
4.3
Cause of death is not entered. Very few dogs have a post-mortem examination, and the cause an 
owner gives has proved unreliable.
4.4
notified_by shows how the latest news reached us: POST, OWNER or VET.
5  exams.csv
5.1
The examination is an echocardiogram, usually with a 24-hour Holter recording. The Registry advises 
one every year. In practice most dogs come about every two years, and many stop altogether when 
they retire from breeding. The postcards continue.
Column
Content
exam_id
Registry number of the result
dog_id
see section 3
exam_date
date of the examination
examiner
VET participating veterinarian; CARD board-certified cardiologist
result
C clear; A affected (DCM present); D deferred, no result obtained
vpc_24h
ventricular premature complexes in 24 hours, where a Holter recording was made. For 
information: the result takes it into account
source
FORM Registry form; CERT earlier certificate (2.5); REVIEW cardiology review (5.3)
date_lodged
date the result was entered
5.2
Deferred means that the dog could not be examined satisfactorily on the day. It says nothing about the 
heart.
Registry Data Manual, edition 9    D. Gonzales, Registrar    7 April 2026

--- page 3 of 3 ---
5.3
Some dogs found affected by a participating veterinarian are sent to a cardiologist for review. Where 
the cardiologist finds the dog clear within 120 days of the first finding, the first finding was mistaken. 
Both rows are kept in the file, and the first is to be read as clear.
5.4
A result that stands after 5.3 may be relied on as the state of the heart on that date. DCM does not go 
away, and no dog with a standing result of A has later been found clear.
5.5
Now and then a form arrives both by post and online and is entered twice under two numbers. The 
duplicates have the same dog, date, examiner and result.
6  Ages
The Registry works out age as days since birth divided by 365.25.
Registry Data Manual, edition 9    D. Gonzales, Registrar    7 April 2026
```

## dogs.csv

[Open the file](inputs/dogs.csv) · CSV table, 193 KB

| dog\_id | date\_of\_birth | sex | color | breeder\_no | litter\_no | enroll\_date | route |
|---|---|---|---|---|---|---|---|
| DP-01012 | 2006-11-02 | FS | Black and Rust | K244 | L2212 | 2012-02-07 | B |
| DP-01013 | 2005-07-05 | M | Black and Rust | K655 | L2044 | 2012-02-07 | B |
| DP-01014 | 2008-08-20 | FS | Black and Rust | K375 | L2530 | 2012-02-07 | B |
| DP-01015 | 2007-05-18 | FS | Red and Rust | K607 | L2314 | 2012-02-08 | B |
| DP-01018 | 2008-02-17 | F | Red and Rust | K223 | L2443 | 2012-02-09 | B |
| DP-01020 | 2010-07-29 | FS | Red and Rust | K371 | L2920 | 2012-02-09 | B |
| DP-01022 | 2006-11-21 | FS | Black and Rust | K641 | L2227 | 2012-02-12 | B |
| DP-01023 | 2010-01-15 | MN | Blue and Rust | K160 | L2797 | 2012-02-12 | B |
| DP-01024 | 2008-03-15 | FS | Blue and Rust | K107 | L2449 | 2012-02-14 | B |
| DP-01025 | 2009-06-04 | F | Black and Rust | K641 | L2680 | 2012-02-16 | B |
| DP-01026 | 2010-06-26 | M | Red and Rust | K648 | L2902 | 2012-02-18 | B |
| DP-01028 | 2007-02-04 | F | Black and Rust | K493 | L2269 | 2012-02-18 | B |
| DP-01030 | 2009-10-28 | MN | Black and Rust | K106 | L2758 | 2012-02-21 | B |
| DP-01036 | 2010-10-21 | F | Black and Rust | K294 | L2983 | 2012-02-21 | B |
| DP-01037 | 2008-08-22 | MN | Black and Rust | K106 | L2536 | 2012-02-22 | B |
| DP-01038 | 2009-08-06 | MN | Fawn and Rust | K106 | L2713 | 2012-02-27 | B |
| DP-01039 | 2009-12-31 | FS | Black and Rust | K578 | L2791 | 2012-03-01 | B |
| DP-01044 | 2005-11-30 | M | Black and Rust | K313 | L2095 | 2012-03-01 | B |
| DP-01046 | 2009-01-29 | MN | Blue and Rust | K273 | L2626 | 2012-03-05 | B |
| DP-01048 | 2007-12-17 | FS | Black and Rust | K227 | L2413 | 2012-03-06 | B |
| DP-01049 | 2008-03-05 | FS | Red and Rust | K641 | L2446 | 2012-03-11 | B |
| DP-01055 | 2009-09-15 | M | Black and Rust | K543 | L2740 | 2012-03-12 | B |
| DP-01061 | 2008-01-20 | M | Black and Rust | K106 | L2431 | 2012-03-13 | B |
| DP-01068 | 2009-09-12 | F | Red and Rust | K578 | L2734 | 2012-03-14 | B |
| DP-01069 | 2010-03-30 | F | Black and Rust | K294 | L2833 | 2012-03-17 | B |
| DP-01072 | 2009-01-28 | FS | Red and Rust | K106 | L2623 | 2012-03-20 | B |
| DP-01076 | 2005-08-06 | MN | Red and Rust | K294 | L2059 | 2012-03-21 | B |
| DP-01077 | 2007-07-13 | MN | Black and Rust | K294 | L2338 | 2012-03-21 | B |
| DP-01078 | 2010-05-06 | F | Red and Rust | K312 | L2854 | 2012-03-23 | B |
| DP-01079 | 2008-11-28 | M | Red and Rust | K673 | L2581 | 2012-03-25 | B |
| DP-01080 | 2008-01-20 | M | Red and Rust | K106 | L2431 | 2012-03-25 | B |
| DP-01081 | 2010-10-10 | FS | Black and Rust | K673 | L2977 | 2012-03-26 | B |
| DP-01082 | 2008-08-20 | FS | Black and Rust | K106 | L2533 | 2012-03-27 | B |
| DP-01083 | 2006-03-04 | F | Black and Rust | K107 | L2119 | 2012-03-28 | B |
| DP-01085 | 2009-07-31 | FS | Black and Rust | K203 | L2710 | 2012-03-31 | B |
| DP-01086 | 2011-01-14 | FS | Red and Rust | K465 | L3025 | 2012-04-01 | B |
| DP-01087 | 2009-01-13 | FS | Black and Rust | K375 | L2608 | 2012-04-02 | B |
| DP-01089 | 2010-05-06 | FS | Red and Rust | K642 | L2857 | 2012-04-02 | B |
| DP-01090 | 2009-03-12 | M | Blue and Rust | K641 | L2653 | 2012-04-07 | B |
| DP-01091 | 2009-06-04 | MN | Black and Rust | K641 | L2680 | 2012-04-08 | B |
| DP-01092 | 2007-01-05 | MN | Black and Rust | K393 | L2251 | 2012-04-08 | B |
| DP-01093 | 2010-04-08 | FS | Red and Rust | K673 | L2836 | 2012-04-08 | B |
| DP-01098 | 2011-01-08 | FS | Black and Rust | K230 | L3022 | 2012-04-08 | B |
| DP-01099 | 2008-03-22 | FS | Red and Rust | K580 | L2452 | 2012-04-11 | B |
| DP-01103 | 2008-05-22 | F | Black and Rust | K455 | L2482 | 2012-04-18 | B |
| DP-01109 | 2011-01-16 | FS | Black and Rust | K578 | L3028 | 2012-04-19 | B |
| DP-01111 | 2009-08-30 | F | Fawn and Rust | K106 | L2722 | 2012-04-23 | B |
| DP-01115 | 2006-11-22 | M | Black and Rust | K673 | L2230 | 2012-04-24 | B |
| DP-01116 | 2007-10-12 | FS | Black and Rust | K641 | L2383 | 2012-04-27 | B |
| DP-01122 | 2007-08-14 | FS | Black and Rust | K273 | L2353 | 2012-04-29 | B |
| DP-01123 | 2010-09-23 | FS | Black and Rust | K480 | L2965 | 2012-04-30 | B |
| DP-01124 | 2006-07-19 | FS | Red and Rust | K439 | L2173 | 2012-04-30 | B |
| DP-01126 | 2010-03-09 | F | Fawn and Rust | K516 | L2821 | 2012-05-01 | B |
| DP-01128 | 2009-10-31 | FS | Black and Rust | K223 | L2764 | 2012-05-03 | B |
| DP-01129 | 2009-07-28 | M | Black and Rust | K312 | L2707 | 2012-05-04 | B |
| DP-01130 | 2010-08-08 | MN | Black and Rust | K246 | L2926 | 2012-05-04 | B |
| DP-01133 | 2006-12-07 | FS | Black and Rust | K106 | L2236 | 2012-05-06 | B |
| DP-01135 | 2005-07-13 | MN | Red and Rust | K106 | L2047 | 2012-05-09 | B |
| DP-01138 | 2010-11-22 | M | Black and Rust | K321 | L2998 | 2012-05-16 | B |

… (3,186 more rows in the original file)

## exams.csv

[Open the file](inputs/exams.csv) · CSV table, 521 KB

| exam\_id | dog\_id | exam\_date | examiner | result | vpc\_24h | source | date\_lodged |
|---|---|---|---|---|---|---|---|
| X200118 | DP-01013 | 2009-09-29 | VET | C | 10 | CERT | 2012-02-09 |
| X200119 | DP-01014 | 2010-09-29 | VET | C |   | CERT | 2012-02-09 |
| X200121 | DP-01015 | 2008-07-30 | VET | C |   | CERT | 2012-02-12 |
| X200123 | DP-01014 | 2011-09-28 | VET | C |   | CERT | 2012-02-13 |
| X200125 | DP-01013 | 2008-12-24 | VET | C |   | CERT | 2012-02-16 |
| X200127 | DP-01018 | 2009-11-04 | VET | C |   | CERT | 2012-02-17 |
| X200129 | DP-01012 | 2012-02-07 | VET | C | 8 | FORM | 2012-02-18 |
| X200132 | DP-01014 | 2012-02-07 | VET | C | 0 | FORM | 2012-02-18 |
| X200133 | DP-01025 | 2012-02-16 | VET | C | 3 | FORM | 2012-02-19 |
| X200135 | DP-01013 | 2010-11-23 | VET | C | 2 | CERT | 2012-02-21 |
| X200137 | DP-01028 | 2012-02-18 | VET | C | 4 | FORM | 2012-02-21 |
| X200139 | DP-01030 | 2012-02-21 | VET | C | 7 | FORM | 2012-02-22 |
| X200141 | DP-01015 | 2012-02-08 | VET | C | 9 | FORM | 2012-02-23 |
| X200143 | DP-01012 | 2010-11-15 | VET | C | 14 | CERT | 2012-02-24 |
| X200146 | DP-01013 | 2012-02-07 | VET | C | 5 | FORM | 2012-02-24 |
| X200147 | DP-01020 | 2012-02-09 | VET | C | 21 | FORM | 2012-02-26 |
| X200149 | DP-01026 | 2012-02-18 | VET | C | 37 | FORM | 2012-02-26 |
| X200151 | DP-01028 | 2008-10-18 | VET | C |   | CERT | 2012-02-26 |
| X200153 | DP-01037 | 2012-02-22 | VET | C | 19 | FORM | 2012-02-26 |
| X200155 | DP-01013 | 2007-09-16 | VET | A | 585 | CERT | 2012-02-27 |
| X200157 | DP-01012 | 2009-02-08 | VET | C | 2 | CERT | 2012-02-28 |
| X200160 | DP-01013 | 2007-10-27 | CARD | C | 1 | CERT | 2012-02-29 |
| X200161 | DP-01015 | 2009-02-25 | VET | C | 7 | CERT | 2012-02-29 |
| X200163 | DP-01012 | 2008-01-24 | VET | C | 6 | CERT | 2012-03-01 |
| X200165 | DP-01022 | 2012-02-12 | VET | C | 16 | FORM | 2012-03-01 |
| X200167 | DP-01023 | 2012-02-12 | VET | C | 0 | FORM | 2012-03-01 |
| X200169 | DP-01025 | 2011-08-11 | VET | C |   | CERT | 2012-03-01 |
| X200171 | DP-01018 | 2012-02-09 | VET | C | 0 | FORM | 2012-03-02 |
| X200174 | DP-01038 | 2010-08-11 | VET | C | 0 | CERT | 2012-03-02 |
| X200175 | DP-01024 | 2012-02-14 | VET | C |   | FORM | 2012-03-04 |
| X200177 | DP-01028 | 2009-07-20 | VET | C |   | CERT | 2012-03-05 |
| X200179 | DP-01028 | 2011-01-01 | VET | C |   | CERT | 2012-03-05 |
| X200181 | DP-01030 | 2010-11-23 | VET | C | 7 | CERT | 2012-03-05 |
| X200183 | DP-01038 | 2011-07-23 | VET | C | 0 | CERT | 2012-03-08 |
| X200185 | DP-01036 | 2012-02-21 | VET | C |   | FORM | 2012-03-10 |
| X200188 | DP-01039 | 2012-03-01 | VET | C | 6 | FORM | 2012-03-10 |
| X200189 | DP-01048 | 2012-03-06 | VET | C | 11 | FORM | 2012-03-12 |
| X200191 | DP-01044 | 2012-03-01 | VET | C |   | FORM | 2012-03-16 |
| X200193 | DP-01055 | 2011-08-04 | CARD | C |   | CERT | 2012-03-16 |
| X200195 | DP-01055 | 2012-03-12 | VET | C | 9 | FORM | 2012-03-16 |
| X200197 | DP-01038 | 2012-02-27 | VET | C | 12 | FORM | 2012-03-20 |
| X200199 | DP-01072 | 2010-11-30 | VET | C |   | CERT | 2012-03-22 |
| X200202 | DP-01072 | 2012-03-20 | VET | C | 12 | FORM | 2012-03-23 |
| X200203 | DP-01068 | 2012-03-14 | VET | C | 0 | FORM | 2012-03-25 |
| X200205 | DP-01046 | 2012-03-05 | CARD | C | 4 | FORM | 2012-03-26 |
| X200207 | DP-01079 | 2012-03-25 | VET | C | 10 | FORM | 2012-03-26 |
| X200209 | DP-01080 | 2012-03-25 | VET | C | 15 | FORM | 2012-03-27 |
| X200211 | DP-01049 | 2012-03-11 | VET | C | 1 | FORM | 2012-03-28 |
| X200213 | DP-01061 | 2009-06-29 | VET | C |   | CERT | 2012-03-28 |
| X200216 | DP-01083 | 2011-09-01 | VET | C |   | CERT | 2012-03-28 |
| X200217 | DP-01076 | 2012-03-21 | VET | C |   | FORM | 2012-03-29 |
| X200219 | DP-01061 | 2011-02-02 | VET | C |   | CERT | 2012-03-30 |
| X200221 | DP-01061 | 2012-03-13 | VET | C | 1 | FORM | 2012-03-30 |
| X200223 | DP-01049 | 2009-09-03 | VET | C | 1 | CERT | 2012-04-03 |
| X200225 | DP-01076 | 2009-08-31 | CARD | C | 3 | CERT | 2012-04-03 |
| X200227 | DP-01082 | 2012-03-27 | VET | C |   | FORM | 2012-04-03 |
| X200230 | DP-01079 | 2011-07-26 | VET | C |   | CERT | 2012-04-04 |
| X200231 | DP-01069 | 2012-03-17 | VET | C | 0 | FORM | 2012-04-06 |
| X200233 | DP-01078 | 2012-03-23 | VET | C | 0 | FORM | 2012-04-06 |

… (10,156 more rows in the original file)

## onset\_v2.py

[Open the file](inputs/onset_v2.py) · Python code, 3 KB

```
#!/usr/bin/env python3
"""
onset_v2.py    DCM onset table for the Registry's annual circular
Brush Creek Doberman Heart Registry

S. Henry    first written 2019-04, last changed 2023-05-11

usage:  python onset_v2.py <folder holding dogs.csv, exams.csv, status.csv>

Prints, for males, females and both together, the percentage with DCM by
ages 3, 5, 7, 9 and 11 and 95% limits. Product-limit method.
Version 1 (2017-2018) was a spreadsheet.
"""
import sys
import pathlib
import numpy as np
import pandas as pd

AGES = [3, 5, 7, 9, 11]


def read(folder):
    p = pathlib.Path(folder)
    dogs = pd.read_csv(p / "dogs.csv", parse_dates=["date_of_birth", "enroll_date"])
    exams = pd.read_csv(p / "exams.csv", parse_dates=["exam_date", "date_lodged"])
    return dogs, exams


def settle_reviews(ex):
    """Manual 5.3: VET finding, then clear at cardiology review within 120 days -> read as clear."""
    rv = ex[(ex.examiner == "CARD") & (ex.result == "C")][["dog_id", "exam_date"]]
    rv = rv.rename(columns={"exam_date": "review"})
    m = ex[(ex.examiner == "VET") & (ex.result == "A")].merge(rv, on="dog_id")
    gap = (m.review - m.exam_date).dt.days
    flow = m.exam_id[(gap >= 0) & (gap <= 120)]
    ex.loc[ex.exam_id.isin(flow), "result"] = "C"
    return ex


def one_row_per_dog(dogs, ex):
    ex = ex[ex.result != "D"].merge(dogs[["dog_id", "date_of_birth"]], on="dog_id")
    ex["age"] = (ex.exam_date - ex.date_of_birth).dt.days / 365.25
    first_a = ex[ex.result == "A"].groupby("dog_id").age.min()
    last_x = ex.groupby("dog_id").age.max()
    d = dogs.set_index("dog_id")
    d["first_a"] = first_a
    d["last_x"] = last_x
    cl = ex[ex.result == "C"].copy()
    cl = cl[cl.age < cl.dog_id.map(first_a).fillna(99)]
    d["last_c"] = cl.groupby("dog_id").age.max()
    # onset taken as half way between the last clear examination and the first affected one;
    # if the first examination on file is already affected, that age is used
    d["event"] = d.first_a.notna()
    d["age"] = np.where(d.event, (d.first_a + d.last_c.fillna(d.first_a)) / 2, d.last_x)
    return d


def product_limit(age, event):
    t = np.sort(np.unique(age[event]))
    n = np.array([(age >= u).sum() for u in t])
    k = np.array([((age == u) & event).sum() for u in t])
    s = np.cumprod(1 - k / n)
    g = np.cumsum(k / (n * (n - k)))
    out = []
    for a in AGES:
        i = np.searchsorted(t, a, side="right") - 1
        sv, se = (1.0, 0.0) if i < 0 else (s[i], s[i] * np.sqrt(g[i]))
        out.append((1 - sv, max(0, 1 - sv - 1.96 * se), min(1, 1 - sv + 1.96 * se)))
    return out


def main():
    dogs, ex = read(sys.argv[1])
    d = one_row_per_dog(dogs, settle_reviews(ex))
    print(f"{len(d)} on file, {int(d.event.sum())} affected")
    print("group     age    pct   lower  upper")
    for name, pick in [("All", d.sex.notna()), ("Males", d.sex.str[0] == "M"), ("Females", d.sex.str[0] == "F")]:
        q = d[pick]
        for a, (f, lo, hi) in zip(AGES, product_limit(q.age.values, q.event.values)):
            print(f"{name:<8}{a:>5}{100*f:>7.1f}{100*lo:>8.1f}{100*hi:>7.1f}")


if __name__ == "__main__":
    main()
```

## status.csv

[Open the file](inputs/status.csv) · CSV table, 86 KB

| dog\_id | status | status\_date | notified\_by |
|---|---|---|---|
| DP-01012 | D | 2015-03-21 | VET |
| DP-01013 | D | 2015-09-12 | POST |
| DP-01014 | D | 2019-11-19 | POST |
| DP-01015 | D | 2022-02-19 | VET |
| DP-01018 | D | 2017-08-01 | VET |
| DP-01020 | D | 2015-11-16 | POST |
| DP-01022 | D | 2022-01-29 | OWNER |
| DP-01023 | D | 2016-06-28 | OWNER |
| DP-01024 | D | 2022-12-27 | POST |
| DP-01025 | L | 2013-03-13 | POST |
| DP-01026 | D | 2019-06-03 | OWNER |
| DP-01028 | D | 2017-08-19 | OWNER |
| DP-01030 | L | 2017-10-28 | POST |
| DP-01036 | D | 2022-08-05 | VET |
| DP-01037 | L | 2016-11-15 | POST |
| DP-01038 | D | 2015-06-07 | OWNER |
| DP-01039 | D | 2017-05-02 | OWNER |
| DP-01044 | L | 2017-03-15 | POST |
| DP-01046 | L | 2013-02-08 | POST |
| DP-01048 | D | 2022-12-23 | POST |
| DP-01049 | D | 2021-03-20 | OWNER |
| DP-01055 | D | 2016-03-26 | POST |
| DP-01061 | D | 2019-03-07 | OWNER |
| DP-01068 | D | 2024-03-04 | POST |
| DP-01069 | D | 2024-03-14 | OWNER |
| DP-01072 | D | 2019-10-04 | POST |
| DP-01076 | D | 2015-11-12 | VET |
| DP-01077 | D | 2018-05-01 | POST |
| DP-01078 | D | 2014-12-20 | POST |
| DP-01079 | D | 2016-03-28 | OWNER |
| DP-01080 | L | 2012-07-29 | POST |
| DP-01081 | D | 2017-04-05 | POST |
| DP-01082 | L | 2016-05-19 | POST |
| DP-01083 | D | 2016-11-15 | POST |
| DP-01085 | D | 2017-05-05 | POST |
| DP-01086 | D | 2019-07-18 | VET |
| DP-01087 | D | 2016-07-07 | POST |
| DP-01089 | D | 2018-10-05 | POST |
| DP-01090 | D | 2020-04-06 | OWNER |
| DP-01091 | D | 2015-01-07 | POST |
| DP-01092 | D | 2013-06-08 | POST |
| DP-01093 | L | 2012-04-19 | POST |
| DP-01098 | D | 2020-12-05 | OWNER |
| DP-01099 | D | 2016-06-16 | POST |
| DP-01103 | L | 2012-09-22 | POST |
| DP-01109 | D | 2019-08-30 | POST |
| DP-01111 | D | 2021-03-19 | OWNER |
| DP-01115 | D | 2015-07-07 | POST |
| DP-01116 | D | 2019-01-05 | OWNER |
| DP-01122 | L | 2013-09-28 | POST |
| DP-01123 | L | 2022-10-07 | POST |
| DP-01124 | D | 2012-11-24 | VET |
| DP-01126 | D | 2022-06-02 | VET |
| DP-01128 | D | 2018-12-30 | VET |
| DP-01129 | L | 2014-12-30 | POST |
| DP-01130 | D | 2023-10-24 | POST |
| DP-01133 | D | 2015-10-21 | POST |
| DP-01135 | D | 2014-04-30 | OWNER |
| DP-01138 | L | 2020-12-21 | POST |

… (3,186 more rows in the original file)
