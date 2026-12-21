# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## IM-214\_PACS\_exception\_handling.docx

[Open the file](inputs/IM-214_PACS_exception_handling.docx) · Word document, 37 KB

#### IM-214 PACS exception handling

Walnut Hollow Orthopaedics & Spine, Imaging. Owner: Barbara Palmer, Imaging Director. Revision 6, effective 03/02/2026.

##### 1. How studies match

PACS matches a study by itself when the accession number and the patient ID in the header both agree with an open order. Anything else goes to the exception queue.

A match, automatic or manual, writes the order's patient name, MRN, birth date, sex, accession number and exam description onto the study. It does not change the study date or time, and it does not change series or image tags (series description, body part, laterality, view).

Matched studies forward to Prairie Arc within two minutes. Exceptions do not forward until they are matched.

##### 2. Identity

A match by hand needs two patient identifiers in the header (name, birth date, MRN) that agree with the order. A plain keying slip in one of them is acceptable when the other evidence agrees. With fewer than two, the technologist who did the exam confirms who it was, and the name of that technologist goes on the worksheet, before the match is keyed.

Use the MRN on the order. Patient record merges are done by Health Information Management (Paul Perkins), not in PACS.

##### 3. Actions and planning times

| Action | What it does                                                                                               | Minutes |
|--------|------------------------------------------------------------------------------------------------------------|---------|
| NONE   | Study is right as it stands                                                                                | 0       |
| MATCH  | Attach the study to an order, or move it from one order to another                                         | 3       |
| EDIT   | Change a header value that a match does not carry                                                          | 3       |
| LINK   | Attach one study to more than one accession number                                                         | 4       |
| MERGE  | Combine two studies of the same patient and exam into one                                                  | 5       |
| SPLIT  | Move selected series or images out of a study into another study                                           | 15      |
| REJECT | Take a study or image out of clinical view. It stays in the quality folder                                 | 2       |
| HOLD   | Lock a study so nobody reads or forwards it. Needs the name of the person who must answer and the question | 1       |
| RESEND | Send an exam again from the modality console, or protect it there. Remote console access counts            | 10      |
| RECALL | Ask one outside destination to remove or replace its copy. One per study per destination                   | 5       |

A study can need more than one action. Add the minutes. The corrected study is sent on to its usual destinations automatically when the last action is saved.

##### 4. Who can do what

Corrections: Noah Rios and Kathryn Payne. Order changes: the ordering provider. Report changes: the radiologist who signed. Portal access: HIM.

Nothing is deleted from PACS. Rejected objects are kept 24 months for repeat analysis.

##### 5. Downtime

Techs keep form IM-201 for each room while the worklist is down. The log goes to Imaging the same day. Type name, birth date, MRN and accession number from the order at the console. When the room is backed up, use the Emergency button and write the patient on the log.

##### Revision history

Rev 6, 03/02/2026: planning times updated. Rev 5, 08/14/2025: Kneeline added as a destination. Rev 4, 01/09/2025: retention of rejected objects.

## device\_and\_destination\_list.xlsx

[Open the file](inputs/device_and_destination_list.xlsx) · Excel workbook, 6 KB

**Sheet: Modalities**

| Imaging device list, rev. 10/2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Station / AE title | Location | Type | Clock | Sends to | Local storage | Send trigger | Remarks |
| DSMDR1 | DSM room 1 | DX | NTP, 10.20.4.5 | PACS | Delete oldest at 85% full | Auto, on exam close |   |
| DSMDR2 | DSM room 2 | DX | Set at console | PACS | Delete oldest at 85% full | Auto, on exam close | Vendor quote for network time card open since 8/2026 |
| DSMCT1 | DSM CT | CT | NTP, 10.20.4.5 | PACS. Robotic protocol also to KNEELINE (via PACS) | Manual delete only | Auto, on exam close |   |
| DSMMR1 | DSM MR | MR | NTP, 10.20.4.5 | PACS | Delete 48 h after exam unless the exam is protected. Job runs 06:00 daily | Auto, by series |   |
| ANKDR1 | Ankeny | DX | NTP, 10.20.4.5 | PACS | Delete oldest at 85% full | Auto, on exam close | Remote console access from DSM works |

**Sheet: Destinations**

| PACS outbound destinations |   |   |   |
|---|---|---|---|
| AE title | Who | What goes | Hours |
| PRAIRIE\_ARC | Prairie Arc Radiology reading group | All matched studies | Reads Mon-Fri 07:00-18:00, Sat 08:00-13:00. After hours line answered |
| KNEELINE | Kneeline Surgical Planning | CT KNEE ROBOTIC PLAN | Mon-Fri 06:00-18:00 |
| PORTAL | MyWalnutHollow patient portal | Final report and its images, on signature | Access is managed by HIM (P. Perkins) |

## downtime\_logs\_1204-1205.pdf

[Open the file](inputs/downtime_logs_1204-1205.pdf) · PDF, 19 KB

```
--- page 1 of 10 ---
Walnut Hollow Orthopaedics & Spine - Imaging downtime log (form IM-201)
Room: DSMDR1    Date: Fri 12/04/2026    Technologist: M. Wallace RT(R)
Time
Patient
DOB
Exam / side
Images
Comments
15:57
Dykstra, Gloria
1/24/1971
C-spine 3V
3
16:13
Fitch, Marlene
10/30/1953
Knee WB 4V R
4
pre-op Mon
16:33
Schoonover, Sandra
12/15/1950
Hip + pelvis L
3
16:52
Postma, Gerald
6/26/1951
Hip + pelvis
bilat
5
both hips, 1 pelvis
17:14
Struve, Isaac
4/1/1961
Shoulder 3V L
3
17:32
Teague, Wayne
8/15/1960
Knee WB 4V R
4
order changed to WB
17:50
McIlrath, Zachary
5/18/1945
Knee WB 4V R
4
18:09
Kleinschmidt, Ruth
7/7/1955
Foot 3V L
3
per Dr H, verbal
Time = first exposure or first scan, by wall clock. Images = count on console, dose report not counted.

--- page 2 of 10 ---
Walnut Hollow Orthopaedics & Spine - Imaging downtime log (form IM-201)
Room: DSMDR2    Date: Fri 12/04/2026    Technologist: N. Rios RT(R)
Time
Patient
DOB
Exam / side
Images
Comments
16:02
Rasmussen, Owen
2/28/1971
Hip + pelvis R
3
16:23
Pohlman, Irene
3/21/1955
Ankle 3V R
3
16:45
Nielsen, James
3/14/1957
Knee 3V L
3
17:03
Farrington, Monica
11/14/1967
Shoulder 3V R
3
17:21
Siebert, Kurt
2/15/1959
L-spine 3V
3
17:42
Aldinger, Heather
7/15/1965
Knee WB 4V L
4
18:05
Goodell, Faith
3/4/1951
Hip + pelvis L
3
Time = first exposure or first scan, by wall clock. Images = count on console, dose report not counted.

--- page 3 of 10 ---
Walnut Hollow Orthopaedics & Spine - Imaging downtime log (form IM-201)
Room: DSMCT1    Date: Fri 12/04/2026    Technologist: K. Payne RT(R)(CT)(MR)
Time
Patient
DOB
Exam / side
Images
Comments
15:59
Eikenberry, Paula
6/17/1953
CT L-spine
378
16:22
Hockett, Glenn
8/7/1953
CT ankle L
410
Time = first exposure or first scan, by wall clock. Images = count on console, dose report not counted.

--- page 4 of 10 ---
Walnut Hollow Orthopaedics & Spine - Imaging downtime log (form IM-201)
Room: DSMMR1    Date: Fri 12/04/2026    Technologist: K. Payne RT(R)(CT)(MR)
Time
Patient
DOB
Exam / side
Images
Comments
16:49
Alvarado, Teresa
12/1/1969
MR shoulder L
175
7 ser, pt moved on last
one, OK
17:36
Phommachanh, Bradley
4/2/1979
MR knee R
169
Time = first exposure or first scan, by wall clock. Images = count on console, dose report not counted.

--- page 5 of 10 ---
Walnut Hollow Orthopaedics & Spine - Imaging downtime log (form IM-201)
Room: ANKDR1    Date: Fri 12/04/2026    Technologist: M. Rose RT(R)
Time
Patient
DOB
Exam / side
Images
Comments
15:59
Jelinek, Bonnie
1/28/1963
L-spine 3V
3
16:22
Peterson, Douglas
9/27/1964
L-spine 3V
3
16:44
Renaud, Shirley
1/16/1949
Shoulder 3V R
3
old card, name changed
17:12
Garrity, Phyllis
10/10/1947
Elbow 3V R
3
17:31
Tesdall, Randall
3/14/1974
Hip + pelvis L
3
17:49
Vlasek, Rachel
7/16/1959
Ankle 3V R
3
18:05
Wessling, Francis
5/11/1949
Ankle 3V R
3
18:22
Service test
1
tube warmup check
Time = first exposure or first scan, by wall clock. Images = count on console, dose report not counted.

--- page 6 of 10 ---
Walnut Hollow Orthopaedics & Spine - Imaging downtime log (form IM-201)
Room: DSMDR1    Date: Sat 12/05/2026    Technologist: N. Rios RT(R)
Time
Patient
DOB
Exam / side
Images
Comments
07:41
QC phantom
3
OK
08:03
Boelman, Harold
5/18/1977
Tib/fib R
2
08:22
Zeller, Bradley
5/1/1963
Hand 3V R
3
08:42
Abdi, Scott
2/10/1943
C-spine 3V
3
09:00
Schaefer, Nancy
1/27/1973
Shoulder 3V L
3
09:19
Calloway, Lorraine
1/8/1941
Ankle 3V R
3
09:38
Ebersole, Tammy
1/12/1962
Shoulder 3V R
3
10:04
Hinrichs, Dale
1/29/1976
Shoulder R
3+1
axillary added 1028
10:39
Frerichs, Dennis
4/4/1945
Knee 3V R
3
10:52
Holcomb, Trevor
1/12/1999
Shoulder L
0
left, not done
10:57
Burkhalter, Stacy
9/9/1988
Ankle 3V R
3
11:19
Mapes, Colleen
4/11/1984
Foot 3V R
3
11:26
Mapes, Colleen
4/11/1984
Ankle 3V R
3
11:47
Nielsen, James Jr
7/30/1986
Shoulder 3V R
3
Jr
12:07
Baumgart, Monica
4/12/1958
C-spine 3V
3
12:24
Petersen, Douglas
2/18/1970
Shoulder 3V R
3
12:45
Nguyen, Angela
6/19/1981
Clavicle R
2
13:02
Dierks, Heather
10/16/1985
Finger 3V R
3
13:21
Christofferson, Philip
4/14/1986
Elbow 3V L
3
13:43
Ramirez, Derek
11/18/1994
C-spine 3V
3
14:08
Uhlenhopp, Vernon
11/12/2003
Foot 3V L
3
Time = first exposure or first scan, by wall clock. Images = count on console, dose report not counted.

--- page 7 of 10 ---
Walnut Hollow Orthopaedics & Spine - Imaging downtime log (form IM-201)
Room: DSMDR2    Date: Sat 12/05/2026    Technologist: M. Wallace RT(R)
Time
Patient
DOB
Exam / side
Images
Comments
07:44
QC phantom
3
OK
08:06
Imhoff, Rachel
5/26/2006
Elbow 3V R
3
08:23
Reinhart, Alan
3/12/1969
Foot 3V R
3
08:41
Haverkamp, Harold
7/24/1965
Knee 3V L
3
08:59
Bruxvoort, Denise
2/7/1945
Shoulder 3V L
3
09:17
Wickham, Scott
6/13/1972
Finger 3V L
3
09:33
Zahradnik, Jason
1/3/2014
Tib/fib R
2
09:54
Feldkamp, Lorraine
11/9/1943
Shoulder 3V L
3
10:13
Sorensen, Brett
3/8/1990
Ankle 3V R
3
10:32
Lanphier, Tyler
9/7/2010
Knee 3V L
3
10:48
--
DR2 froze. Hard restart.
Back up 1057. Using
Emergency button to catch
up
11:10
Lindgren, Joanne
4/19/1963
Ankle 3V R
3
11:29
Espinoza, Rafael
2/25/2009
Wrist 3V L
3
11:46
Vandeventer, Dennis
9/27/1986
Elbow 3V L
3
12:09
Huisman, Carter
10/12/1997
Ankle 3V R
3
splint on
12:27
Grimm, Patricia
12/13/1956
Wrist 3V L
3
12:45
Niebuhr, Glenn
5/1/1983
Tib/fib L
2
13:06
Tvedt, Marcia
6/2/1974
Ankle 3V R
4
mortise x2
13:25
Wendling, Connor
8/21/2003
Wrist 3V L
3
13:40
Ostrander, Evan
5/6/2013
Hand 3V R
3
brothers, back to back
13:40
Ostrander, Ethan
5/6/2013
Hand 3V R
3
14:03
Bergstrom, Marcus
7/19/2006
Clavicle L
2
14:20
Redfern, Sandra
4/4/1964
Foot 3V L
3
14:41
--
send queue was still paused
from restart, released
Time = first exposure or first scan, by wall clock. Images = count on console, dose report not counted.

--- page 8 of 10 ---
Walnut Hollow Orthopaedics & Spine - Imaging downtime log (form IM-201)
Room: DSMCT1    Date: Sat 12/05/2026    Technologist: K. Payne RT(R)(CT)(MR)
Time
Patient
DOB
Exam / side
Images
Comments
08:11
Nachtigal, Neil
3/4/1968
CT wrist R
302
09:14
Thiessen, Roger
8/9/1958
CT knee robotic
R
410
09:41
Kessler, Donald
3/22/1955
CT knee robotic
R
430
sched 0900, in late from
truck
10:19
Koopman, Nancy
8/12/1958
CT ankle R
392
Time = first exposure or first scan, by wall clock. Images = count on console, dose report not counted.

--- page 9 of 10 ---
Walnut Hollow Orthopaedics & Spine - Imaging downtime log (form IM-201)
Room: DSMMR1    Date: Sat 12/05/2026    Technologist: K. Payne RT(R)(CT)(MR)
Time
Patient
DOB
Exam / side
Images
Comments
11:05
Beckwith, Zachary
11/15/1976
MR L-spine
96
11:52
Maddox, Owen
10/13/1986
MR knee L
175
12:40
Kinnick, Luis
2/26/1978
MR shoulder R
177
Time = first exposure or first scan, by wall clock. Images = count on console, dose report not counted.

--- page 10 of 10 ---
Walnut Hollow Orthopaedics & Spine - Imaging downtime log (form IM-201)
Room: ANKDR1    Date: Sat 12/05/2026    Technologist: M. Rose RT(R)
Time
Patient
DOB
Exam / side
Images
Comments
07:52
QC phantom
3
OK
08:07
Tran, Kelsey
7/8/1973
Hand 3V R
3
08:28
Moeller, Olivia
8/28/2004
Clavicle L
2
08:45
Heffron, Vernon
3/18/1944
Tib/fib R
2
09:06
Pavelka, Luis
8/17/2016
Knee 3V L
3
09:23
Eggers, Rhonda
9/18/1959
Knee 3V bilat
4
standing AP + sunrise both
knees together
09:44
Mahaffey, Alan
11/15/1998
Shoulder 3V L
3
10:02
Quade, Kurt
11/8/1957
Elbow 3V L
3
10:22
Vander Ploeg, Linda
5/17/1965
Knee 3V R
3
10:43
Schroder, Karen
2/3/1968
Knee 3V R
3
left before Dr G saw films.
Told her we would call
11:02
Carstens, Wendy
11/5/1962
Wrist + nav L
4
network dropped on send,
resent
11:23
Oakland, Denise
5/8/2011
Finger 3V R
3
11:40
Barrientos, Hector
3/3/1979
Ankle 3V L
3
"
"
"
Foot 3V L
3
verbal add, Dr G
12:03
Kowalczyk, Nadine
7/14/1971
Wrist 3V R
3
splint on
12:21
Vos-Meyer, Kathy
11/19/1972
Knee 3V L
3
12:32
Castellanos, Ines
6/16/1986
Foot R
0
left w/o being seen
12:40
Yoder, Faith
7/22/1972
Foot 3V R
3
12:59
Ingersoll, Melissa
12/22/1981
Ankle 3V L
3
order changed
13:17
Osterhaus, Amy
5/27/1992
Hand 3V R
3
13:36
Sadler, Jason
12/10/2011
Elbow 3V R
3
13:56
Olberding, Randall
8/15/2006
Knee 3V L
3
14:13
Gerdes, Tyler
9/19/1943
Hand 3V L
3
Time = first exposure or first scan, by wall clock. Images = count on console, dose report not counted.
```

## ehr\_imaging\_orders\_1204-1205.csv

[Open the file](inputs/ehr_imaging_orders_1204-1205.csv) · CSV table, 18 KB

| Accession | OrderStatus | MRN | LastName | FirstName | MI | Suffix | DOB | Sex | ExamCode | ExamDescription | Side | VisitType | Site | OrderingProvider | OrderedAt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E26-118487 | No Show | 2779583 | Hadzic | Eric | D |   | 1966-05-04 | M | MKNEW | MR KNEE WO | LEFT | Scheduled | DSM | HARRIS, DEBORAH MD | 11/12/2026 12:39 |
| E26-118669 | No Show | 2171802 | Stoltz | Brenda | J |   | 1953-05-15 | F | MLSPW | MR LUMBAR SPINE WO |   | Scheduled | DSM | HARRIS, DEBORAH MD | 11/13/2026 08:31 |
| E26-118784 | Arrived | 2846535 | Nachtigal | Neil | B |   | 1968-03-04 | M | CWRIW | CT WRIST WO | RIGHT | Scheduled | DSM | GRIFFIN, WEI MD | 11/13/2026 13:15 |
| E26-118898 | Exam Complete | 2561113 | Alvarado | Teresa |   |   | 1969-12-01 | F | MSHOW | MR SHOULDER WO | LEFT | Scheduled | DSM | GRIFFIN, WEI MD | 11/18/2026 13:04 |
| E26-118969 | Exam Complete | 2046692 | Kessler | Donald | R |   | 1955-03-22 | M | CKNRB | CT KNEE ROBOTIC PLAN WO | RIGHT | Scheduled | DSM | HARRIS, DEBORAH MD | 11/18/2026 14:20 |
| E26-119135 | Arrived | 2828743 | Kinnick | Luis | L |   | 1978-02-26 | M | MSHOW | MR SHOULDER WO | RIGHT | Scheduled | DSM | GRIFFIN, WEI MD | 11/20/2026 10:01 |
| E26-119284 | Exam Complete | 2917882 | Beckwith | Zachary | C |   | 1976-11-15 | M | MLSPW | MR LUMBAR SPINE WO |   | Scheduled | DSM | HARRIS, DEBORAH MD | 11/20/2026 12:04 |
| E26-119529 | Arrived | 2971099 | Phommachanh | Bradley | B |   | 1979-04-02 | M | MKNEW | MR KNEE WO | RIGHT | Scheduled | DSM | HARRIS, DEBORAH MD | 11/20/2026 12:51 |
| E26-119587 | Arrived | 2719170 | Thiessen | Roger | A |   | 1958-08-09 | M | CKNRB | CT KNEE ROBOTIC PLAN WO | RIGHT | Scheduled | DSM | HARRIS, DEBORAH MD | 11/23/2026 08:06 |
| E26-119637 | Arrived | 2929914 | Maddox | Owen | J |   | 1986-10-13 | M | MKNEW | MR KNEE WO | LEFT | Scheduled | DSM | GRIFFIN, WEI MD | 11/23/2026 10:48 |
| E26-119767 | Arrived | 2508677 | Koopman | Nancy | B |   | 1958-08-12 | F | CANKW | CT ANKLE WO | RIGHT | Scheduled | DSM | GRIFFIN, WEI MD | 11/24/2026 08:34 |
| E26-119848 | Arrived | 2159097 | Eikenberry | Paula | L |   | 1953-06-17 | F | CLSPW | CT LUMBAR SPINE WO |   | Scheduled | DSM | GRIFFIN, WEI MD | 11/24/2026 10:35 |
| E26-120043 | Exam Complete | 2550264 | Hockett | Glenn | S |   | 1953-08-07 | M | CANKW | CT ANKLE WO | LEFT | Scheduled | DSM | GRIFFIN, WEI MD | 11/24/2026 15:27 |
| E26-120046 | Arrived | 2796058 | Dykstra | Gloria | E |   | 1971-01-24 | F | XCSP3 | XR CERVICAL SPINE 3V |   | Clinic | DSM | HARRIS, DEBORAH MD | 12/04/2026 15:44 |
| E26-120048 | Final Report | 2451554 | Rasmussen | Owen | R |   | 1971-02-28 | M | XHIP2 | XR HIP W PELVIS 2-3V | RIGHT | Clinic | DSM | GRIFFIN, WEI MD | 12/04/2026 15:46 |
| E26-120050 | Arrived | 2239588 | Jelinek | Bonnie | D |   | 1963-01-28 | F | XLSP3 | XR LUMBAR SPINE 3V |   | Clinic | ANK | GRIFFIN, WEI MD | 12/04/2026 15:47 |
| E26-120053 | No Show | 2188733 | Tollefson | Monica | C |   | 1945-01-04 | F | XKNE4 | XR KNEE 4V WB | RIGHT | Clinic | DSM | HARRIS, DEBORAH MD | 12/04/2026 15:54 |
| E26-120055 | Exam Complete | 2317858 | Fitch | Marlene | J |   | 1953-10-30 | F | XKNE4 | XR KNEE 4V WB | LEFT | Clinic | DSM | HARRIS, DEBORAH MD | 12/04/2026 15:58 |
| E26-120056 | Arrived | 2334477 | Pohlman | Irene | T |   | 1955-03-21 | F | XANK3 | XR ANKLE 3V | RIGHT | Clinic | DSM | GRIFFIN, WEI MD | 12/04/2026 16:09 |
| E26-120058 | Final Report | 2675333 | Peterson | Douglas | W |   | 1964-09-27 | M | XLSP3 | XR LUMBAR SPINE 3V |   | Clinic | ANK | GRIFFIN, WEI MD | 12/04/2026 16:12 |
| E26-120060 | Cancelled | 2881062 | Delgado | Bonnie | R |   | 1974-01-19 | F | XHIP2 | XR HIP W PELVIS 2-3V | LEFT | Clinic | DSM | HARRIS, DEBORAH MD | 12/04/2026 16:15 |
| E26-120063 | Final Report | 2337987 | Schoonover | Sandra | B |   | 1950-12-15 | F | XHIP2 | XR HIP W PELVIS 2-3V | LEFT | Clinic | DSM | HARRIS, DEBORAH MD | 12/04/2026 16:23 |
| E26-120064 | Arrived | 2928510 | Renaud | Shirley | F |   | 1949-01-16 | F | XSHO3 | XR SHOULDER 3V | RIGHT | Clinic | ANK | GRIFFIN, WEI MD | 12/04/2026 16:28 |
| E26-120067 | No Show | 2603067 | Lenertz | Kurt |   |   | 1946-10-05 | M | XLSP3 | XR LUMBAR SPINE 3V |   | Clinic | DSM | HARRIS, DEBORAH MD | 12/04/2026 16:33 |
| E26-120068 | Exam Complete | 2247760 | Nielsen | James | H |   | 1957-03-14 | M | XKNE3 | XR KNEE 3V | LEFT | Clinic | DSM | HARRIS, DEBORAH MD | 12/04/2026 16:33 |
| E26-120071 | Arrived | 2248061 | Postma | Gerald | W |   | 1951-06-26 | M | XHIP2 | XR HIP W PELVIS 2-3V | RIGHT | Clinic | DSM | HARRIS, DEBORAH MD | 12/04/2026 16:44 |
| E26-120074 | Arrived | 2248061 | Postma | Gerald | W |   | 1951-06-26 | M | XHIP2 | XR HIP W PELVIS 2-3V | LEFT | Clinic | DSM | HARRIS, DEBORAH MD | 12/04/2026 16:45 |
| E26-120075 | Final Report | 2807478 | Farrington | Monica | S |   | 1967-11-14 | F | XSHO3 | XR SHOULDER 3V | RIGHT | Clinic | DSM | GRIFFIN, WEI MD | 12/04/2026 16:53 |
| E26-120077 | No Show | 2663447 | Klocke | Faith | B |   | 1974-11-13 | F | XFOO3 | XR FOOT 3V | LEFT | Clinic | DSM | HARRIS, DEBORAH MD | 12/04/2026 16:57 |
| E26-120080 | Final Report | 2776886 | Struve | Isaac | M |   | 1961-04-01 | M | XSHO3 | XR SHOULDER 3V | LEFT | Clinic | DSM | HARRIS, DEBORAH MD | 12/04/2026 16:58 |
| E26-120082 | Arrived | 2254260 | Garrity | Phyllis | V |   | 1947-10-10 | F | XELB3 | XR ELBOW 3V | RIGHT | Clinic | ANK | GRIFFIN, WEI MD | 12/04/2026 17:04 |
| E26-120084 | Cancelled | 2699640 | Okafor | Heather | C |   | 1961-10-27 | F | XSHO3 | XR SHOULDER 3V | LEFT | Clinic | DSM | HARRIS, DEBORAH MD | 12/04/2026 17:10 |
| E26-120087 | Final Report | 2730480 | Siebert | Kurt | B |   | 1959-02-15 | M | XLSP3 | XR LUMBAR SPINE 3V |   | Clinic | DSM | GRIFFIN, WEI MD | 12/04/2026 17:12 |
| E26-120090 | Final Report | 2639544 | Tesdall | Randall | J |   | 1974-03-14 | M | XHIP2 | XR HIP W PELVIS 2-3V | LEFT | Clinic | ANK | GRIFFIN, WEI MD | 12/04/2026 17:16 |
| E26-120091 | Cancelled | 2228356 | Teague | Wayne | O |   | 1960-08-15 | M | XKNE3 | XR KNEE 3V | RIGHT | Clinic | DSM | HARRIS, DEBORAH MD | 12/04/2026 17:18 |
| E26-120092 | Arrived | 2228356 | Teague | Wayne | O |   | 1960-08-15 | M | XKNE4 | XR KNEE 4V WB | RIGHT | Clinic | DSM | HARRIS, DEBORAH MD | 12/04/2026 17:24 |
| E26-120095 | Final Report | 2944821 | Aldinger | Heather | E |   | 1965-07-15 | F | XKNE4 | XR KNEE 4V WB | LEFT | Clinic | DSM | HARRIS, DEBORAH MD | 12/04/2026 17:29 |
| E26-120097 | Arrived | 2224880 | Vlasek | Rachel | T |   | 1959-07-16 | F | XANK3 | XR ANKLE 3V | RIGHT | Clinic | ANK | GRIFFIN, WEI MD | 12/04/2026 17:35 |
| E26-120098 | Arrived | 2656112 | McIlrath | Zachary | J |   | 1945-05-18 | M | XKNE4 | XR KNEE 4V WB | RIGHT | Clinic | DSM | HARRIS, DEBORAH MD | 12/04/2026 17:41 |
| E26-120099 | Exam Complete | 2923386 | Goodell | Faith | R |   | 1951-03-04 | F | XHIP2 | XR HIP W PELVIS 2-3V | LEFT | Clinic | DSM | GRIFFIN, WEI MD | 12/04/2026 17:50 |
| E26-120100 | Arrived | 2322549 | Wessling | Francis | R |   | 1949-05-11 | M | XANK3 | XR ANKLE 3V | RIGHT | Clinic | ANK | GRIFFIN, WEI MD | 12/04/2026 17:53 |
| E26-120103 | Arrived | 2598067 | Boelman | Harold | R |   | 1977-05-18 | M | XTIB2 | XR TIB FIB 2V | RIGHT | Walk-in | DSM | HARRIS, DEBORAH MD | 12/05/2026 07:51 |
| E26-120105 | Exam Complete | 2408363 | Imhoff | Rachel | R |   | 2006-05-26 | F | XELB3 | XR ELBOW 3V | RIGHT | Walk-in | DSM | HARRIS, DEBORAH MD | 12/05/2026 07:52 |
| E26-120106 | Arrived | 2849090 | Tran | Kelsey | A |   | 1973-07-08 | F | XHND3 | XR HAND 3V | RIGHT | Walk-in | ANK | GRIFFIN, WEI MD | 12/05/2026 07:52 |
| E26-120109 | Arrived | 2185228 | Zeller | Bradley | E |   | 1963-05-01 | M | XHND3 | XR HAND 3V | RIGHT | Walk-in | DSM | HARRIS, DEBORAH MD | 12/05/2026 08:12 |
| E26-120110 | Arrived | 2686749 | Reinhart | Alan | A |   | 1969-03-12 | M | XFOO3 | XR FOOT 3V | RIGHT | Walk-in | DSM | HARRIS, DEBORAH MD | 12/05/2026 08:12 |
| E26-120112 | Exam Complete | 2620348 | Moeller | Olivia | E |   | 2004-08-28 | F | XCLA2 | XR CLAVICLE 2V | LEFT | Walk-in | ANK | GRIFFIN, WEI MD | 12/05/2026 08:17 |
| E26-120113 | Exam Complete | 2120004 | Abdi | Scott | E |   | 1943-02-10 | M | XCSP3 | XR CERVICAL SPINE 3V |   | Walk-in | DSM | HARRIS, DEBORAH MD | 12/05/2026 08:27 |
| E26-120116 | Arrived | 2538590 | Haverkamp | Harold | R |   | 1965-07-24 | M | XKNE3 | XR KNEE 3V | LEFT | Walk-in | DSM | GRIFFIN, WEI MD | 12/05/2026 08:32 |
| E26-120117 | Arrived | 2412713 | Heffron | Vernon | T |   | 1944-03-18 | M | XTIB2 | XR TIB FIB 2V | RIGHT | Walk-in | ANK | GRIFFIN, WEI MD | 12/05/2026 08:35 |
| E26-120118 | Arrived | 2447059 | Bruxvoort | Denise | K |   | 1945-02-07 | F | XSHO3 | XR SHOULDER 3V | LEFT | Walk-in | DSM | GRIFFIN, WEI MD | 12/05/2026 08:48 |
| E26-120119 | Exam Complete | 2111129 | Schaefer | Nancy | L |   | 1973-01-27 | F | XSHO3 | XR SHOULDER 3V | LEFT | Walk-in | DSM | HARRIS, DEBORAH MD | 12/05/2026 08:50 |
| E26-120120 | Exam Complete | 2211032 | Pavelka | Luis | T |   | 2016-08-17 | M | XKNE3 | XR KNEE 3V | LEFT | Walk-in | ANK | GRIFFIN, WEI MD | 12/05/2026 08:58 |
| E26-120123 | Arrived | 2364959 | Wickham | Scott | C |   | 1972-06-13 | M | XFNG3 | XR FINGER 3V | LEFT | Walk-in | DSM | GRIFFIN, WEI MD | 12/05/2026 09:02 |
| E26-120125 | Exam Complete | 2250033 | Calloway | Lorraine | D |   | 1941-01-08 | F | XANK3 | XR ANKLE 3V | RIGHT | Walk-in | DSM | HARRIS, DEBORAH MD | 12/05/2026 09:11 |
| E26-120126 | Exam Complete | 2280270 | Eggers | Rhonda | S |   | 1959-09-18 | F | XKNE3 | XR KNEE 3V | RIGHT | Walk-in | ANK | GRIFFIN, WEI MD | 12/05/2026 09:12 |
| E26-120128 | Arrived | 2280270 | Eggers | Rhonda | S |   | 1959-09-18 | F | XKNE3 | XR KNEE 3V | LEFT | Walk-in | ANK | GRIFFIN, WEI MD | 12/05/2026 09:13 |
| E26-120129 | Arrived | 2409165 | Ebersole | Tammy | B |   | 1962-01-12 | F | XSHO3 | XR SHOULDER 3V | RIGHT | Walk-in | DSM | HARRIS, DEBORAH MD | 12/05/2026 09:21 |
| E26-120132 | Arrived | 2499754 | Zahradnik | Jason | A |   | 2014-01-03 | M | XTIB2 | XR TIB FIB 2V | RIGHT | Walk-in | DSM | GRIFFIN, WEI MD | 12/05/2026 09:21 |

… (46 more rows and more columns in the original file)

## final\_reports\_prairie\_arc.txt

[Open the file](inputs/final_reports_prairie_arc.txt) · text, 4 KB

```
PRAIRIE ARC RADIOLOGY, P.C.
Final reports returned to Walnut Hollow Orthopaedics & Spine, 12/04/2026 - 12/05/2026
Printed 12/06/2026 11:48

========================================================================
Accession: E26-120058    MRN: 2675333    Patient: PETERSON, DOUGLAS W
Exam: XR LUMBAR SPINE 3V    Performed: 12/04/2026 16:21
Radiologist: Kwame Ortiz, MD    Signed: 12/04/2026 17:52

FINDINGS: 3 images. Five lumbar type vertebrae. Alignment is maintained. Disc space
narrowing at L4-L5 and L5-S1.

IMPRESSION: Lower lumbar degenerative disc disease.

========================================================================
Accession: E26-120048    MRN: 2451554    Patient: RASMUSSEN, OWEN R
Exam: XR HIP W PELVIS 2-3V RIGHT    Performed: 12/04/2026 16:02
Radiologist: Kwame Ortiz, MD    Signed: 12/04/2026 17:54

FINDINGS: 3 images. Hip joint spaces are preserved. No fracture. Pelvic ring intact.

IMPRESSION: No acute osseous abnormality.

========================================================================
Accession: E26-120063    MRN: 2337987    Patient: SCHOONOVER, SANDRA B
Exam: XR HIP W PELVIS 2-3V LEFT    Performed: 12/04/2026 16:33
Radiologist: Kwame Ortiz, MD    Signed: 12/04/2026 18:35

FINDINGS: 3 images. Hip joint spaces are preserved. No fracture. Pelvic ring intact.

IMPRESSION: No acute osseous abnormality.

========================================================================
Accession: E26-120075    MRN: 2807478    Patient: FARRINGTON, MONICA S
Exam: XR SHOULDER 3V RIGHT    Performed: 12/04/2026 17:04
Radiologist: Kwame Ortiz, MD    Signed: 12/04/2026 18:41

FINDINGS: 3 images. Glenohumeral alignment is maintained. Mild AC joint degenerative
change.

IMPRESSION: No acute osseous abnormality.

========================================================================
Accession: E26-120080    MRN: 2776886    Patient: STRUVE, ISAAC M
Exam: XR SHOULDER 3V LEFT    Performed: 12/04/2026 17:13
Radiologist: Kwame Ortiz, MD    Signed: 12/04/2026 19:17

FINDINGS: 3 images. Glenohumeral alignment is maintained. Mild AC joint degenerative
change.

IMPRESSION: No acute osseous abnormality.

========================================================================
Accession: E26-120087    MRN: 2730480    Patient: SIEBERT, KURT B
Exam: XR LUMBAR SPINE 3V    Performed: 12/04/2026 17:22
Radiologist: Kwame Ortiz, MD    Signed: 12/04/2026 19:19

FINDINGS: 3 images. Five lumbar type vertebrae. Alignment is maintained. Disc space
narrowing at L4-L5 and L5-S1.

IMPRESSION: Lower lumbar degenerative disc disease.

========================================================================
Accession: E26-120090    MRN: 2639544    Patient: TESDALL, RANDALL J
Exam: XR HIP W PELVIS 2-3V LEFT    Performed: 12/04/2026 17:30
Radiologist: Kwame Ortiz, MD    Signed: 12/04/2026 19:30

FINDINGS: 3 images. Hip joint spaces are preserved. No fracture. Pelvic ring intact.

IMPRESSION: No acute osseous abnormality.

========================================================================
Accession: E26-120095    MRN: 2944821    Patient: ALDINGER, HEATHER E
Exam: XR KNEE 4V WB LEFT    Performed: 12/04/2026 17:43
Radiologist: Kwame Ortiz, MD    Signed: 12/04/2026 19:37

FINDINGS: 4 images. No acute fracture. Mild to moderate medial compartment joint space
narrowing.

IMPRESSION: Medial compartment osteoarthritis. No acute finding.

========================================================================
Accession: E26-120143    MRN: 2010705    Patient: VANDER PLOEG, LINDA K
Exam: XR KNEE 3V RIGHT    Performed: 12/05/2026 10:22
Radiologist: Kwame Ortiz, MD    Signed: 12/05/2026 12:18

FINDINGS: Six images of the right knee in two sets, acquired at approximately 10:22 and
10:43. First set: no fracture. Mild medial joint space narrowing. No effusion. Second
set: nondisplaced fracture of the lateral tibial plateau, with a lipohemarthrosis on the
cross-table lateral.

IMPRESSION: Nondisplaced lateral tibial plateau fracture with lipohemarthrosis, seen on
the second set. Protected weight bearing and CT recommended.

Result called to the Ankeny walk-in desk 12:21 for this patient.
```

## kneeline\_case\_status.eml

[Open the file](inputs/kneeline_case_status.eml) · email, 1 KB

```
From: Kneeline Case Desk <cases@kneelineplanning.com>
To: Imaging <imaging@walnuthollowortho.com>
Cc: OR Desk <ordesk@walnuthollowortho.com>
Date: Sun, 06 Dec 2026 10:12:44 -0600
Subject: Case status, Dr. Harris, 12/07 and 12/08

Hello,

Status on the two robotic knees this week.

KL-60418  KESSLER, DONALD  right TKA, Mon 12/07 07:30
Plan posted and released to the robot Sat 12/05 at 16:40. The CT came in as
eight image series, two complete hip-knee-ankle sets. Our planner used the
first set (series 1 to 4) and treated series 5 to 8 as a repeat. Plan is
femur 6, tibia 5.

KL-60421  THIESSEN, ROGER  right TKA, Tue 12/08 07:15
No CT received. We need it by 14:00 Monday to have a plan ready for Tuesday.

If the source CT for a case changes after release we withdraw the plan and
build a new one. Allow 4 hours 30 minutes from the time the CT reaches us.
The case desk is back at 06:00 Monday. CTs sent before then wait for the desk.
Plan withdrawals only: leave a message at 515-555-0148, the on-call planner
checks it every hour through the weekend.

Case Desk
Kneeline Surgical Planning
```

## marker\_check\_1206.xlsx

[Open the file](inputs/marker_check_1206.xlsx) · Excel workbook, 8 KB

**Sheet: Markers**

| Lead marker check, all radiograph studies 12/04 - 12/05 |   |   |   |   |   |
|---|---|---|---|---|---|
| Opened each study in the viewer Sun 12/06 and wrote down the lead marker in the image. N. Rios |   |   |   |   |   |
| StudyNo | Name on study | Station | Images opened | Marker in image | Note |
| W001 | DYKSTRA^GLORIA^E | DSMDR1 | 3 | R on AP |   |
| W002 | JELINEK^BONNIE^D | ANKDR1 | 3 | R on AP |   |
| W003 | RASMUSSEN^OWEN^R | DSMDR2 | 3 | R |   |
| W005 | FITCH^MARLENE^J | DSMDR1 | 4 | R |   |
| W006 | PETERSON^DOUGLAS^W | ANKDR1 | 3 | R on AP |   |
| W007 | POHLMAN^IRENE^T | DSMDR2 | 3 | R |   |
| W009 | SCHOONOVER^SANDRA^B | DSMDR1 | 3 | L |   |
| W010 | DAHL^SHIRLEY | ANKDR1 | 3 | R |   |
| W011 | NIELSEN^JAMES^H | DSMDR2 | 3 | L |   |
| W012 | POSTMA^GERALD^W | DSMDR1 | 5 | R and L |   |
| W013 | FARRINGTON^MONICA^S | DSMDR2 | 3 | R |   |
| W014 | STRUVE^ISAAC^M | DSMDR1 | 3 | L |   |
| W016 | SIEBERT^KURT^B | DSMDR2 | 3 | R on AP |   |
| W017 | TESDALL^RANDALL^J | ANKDR1 | 3 | L |   |
| W018 | TEAGUE^WAYNE^O | DSMDR1 | 4 | R |   |
| W019 | ALDINGER^HEATHER^E | DSMDR2 | 4 | L |   |
| W020 | VLAESK^RACHEL | ANKDR1 | 3 | R |   |
| W021 | MCILRATH^ZACHARY^J | DSMDR1 | 4 | R |   |
| W022 | WESSLING^FRANCIS^R | ANKDR1 | 3 | R |   |
| W023 | GOODELL^FAITH^R | DSMDR2 | 3 | L |   |
| W025 | KLEINSCHMIDT^RUTH^E | DSMDR1 | 3 | L |   |
| W030 | HAROLD^BOELMAN | DSMDR1 | 2 | R |   |
| W031 | IMHOFF^RACHEL^R | DSMDR2 | 3 | R |   |
| W032 | TRAN^KELSEY^A | ANKDR1 | 3 | R |   |
| W033 | ZELLER^BRADLEY^E | DSMDR1 | 3 | R |   |
| W035 | REINHART^ALAN^A | DSMDR2 | 3 | R |   |
| W036 | MOELLER^OLIVIA^E | ANKDR1 | 2 | L |   |
| W037 | HAVERKAMP^HAROLD^R | DSMDR2 | 3 | L |   |
| W038 | ABDI^SCOTT^E | DSMDR1 | 3 | R on AP |   |
| W039 | HEFFRON^VERNON^T | ANKDR1 | 2 | R |   |
| W040 | BRUXVORT^DENISE | DSMDR2 | 3 | L |   |
| W041 | SCHAEFER^NANCY^L | DSMDR1 | 3 | L |   |
| W042 | PAVELKA^LUIS^T | ANKDR1 | 3 | L |   |
| W043 | WICKHAM^SCOTT^C | DSMDR2 | 3 | L |   |
| W044 | CALLOWAY^LORRAINE^D | DSMDR1 | 3 | R |   |
| W045 | EGGERS^RHONDA^S | ANKDR1 | 4 | R and L |   |
| W046 | JASON^ZAHRADNIK | DSMDR2 | 2 | R |   |
| W047 | EBERSOLE^TAMMY^B | DSMDR1 | 3 | R |   |
| W048 | MAHAFEY^ALAN | ANKDR1 | 3 | L |   |
| W050 | FELDKAMP^LORRAINE^S | DSMDR2 | 3 | L |   |
| W051 | QUADE^KURT^K | ANKDR1 | 3 | L |   |
| W052 | HINRICHS^DALE^E | DSMDR1 | 3 | R |   |
| W053 | SORENSEN^BRETT^D | DSMDR2 | 3 | R |   |
| W054 | VANDER PLOEG^LINDA^K | ANKDR1 | 3 | R |   |
| W055 | HINRICHS^DALE^E | DSMDR1 | 1 | R |   |
| W057 | LANPHIER^TYLER^K | DSMDR2 | 3 | L |   |
| W058 | FRERICHS^DENNIS^T | DSMDR1 | 3 | R |   |
| W059 | VANDER PLOEG^LINDA^K | ANKDR1 | 3 | R |   |
| W060 | BURKHALTER^STACY^R | DSMDR1 | 3 | R |   |
| W061 | CARSTENS^WENDY^B | ANKDR1 | 2 | L |   |
| W062 | CARSTENS^WENDY^B | ANKDR1 | 4 | L |   |
| W063 | MAPES^COLLEEN^T | DSMDR1 | 3 | R |   |
| W064 | OAKLAND^DENISE^E | ANKDR1 | 3 | R |   |
| W065 | MAPES^COLLEEN^T | DSMDR1 | 3 | R |   |
| W067 | BARRIENTOS^HECTOR | ANKDR1 | 3 | L |   |
| W068 | BARRIENTOS^HECTOR | ANKDR1 | 3 | L |   |
| W069 | NIELSEN^JAMES | DSMDR1 | 3 | R |   |

… (27 more rows in the original file)

## or\_schedule\_1207-1208.pdf

[Open the file](inputs/or_schedule_1207-1208.pdf) · PDF, 3 KB

```
Walnut Hollow Orthopaedics & Spine Surgery Center
Operating room schedule, printed Sun 12/06/2026 11:05. Rooms OR1 and OR2.
Monday 12/07/2026
Start
Room
Patient
Procedure
Surgeon
Est.
07:15
OR2
Fitch, Marlene
MRN 2317858
RIGHT total knee arthroplasty, conventional
GRIFFIN
80 min
07:30
OR1
Kessler, Donald
MRN 2046692
RIGHT total knee arthroplasty, ROBOTIC.
Kneeline plan
HARRIS
120 min
09:15
OR2
Huisman, Carter
MRN 2347637
RIGHT ankle ORIF. Add-on from Sat walk-in
GRIFFIN
75 min
10:15
OR1
Postma, Gerald
MRN 2248061
LEFT total hip arthroplasty
HARRIS
105 min
11:00
OR2
Kowalczyk, Nadine
MRN 2214629
RIGHT distal radius ORIF. Add-on from Sat
walk-in
GRIFFIN
75 min
13:00
OR2
Carstens, Wendy
MRN 2012473
LEFT scaphoid percutaneous fixation. Add-on
from Sat walk-in
GRIFFIN
60 min
13:00
OR1
OPEN
Block released 12/03, open to 15:30
Tuesday 12/08/2026
Start
Room
Patient
Procedure
Surgeon
Est.
07:15
OR1
Thiessen, Roger
MRN 2719170
RIGHT total knee arthroplasty, ROBOTIC.
Kneeline plan
HARRIS
120 min
07:30
OR2
Alvarado, Teresa
MRN 2561113
LEFT shoulder arthroscopy, rotator cuff repair
GRIFFIN
90 min
10:00
OR1
Broadwell, Simon
MRN 2203916
LEFT knee arthroscopy (imaged 11/18)
HARRIS
60 min
10:00
OR2
Maske, Joan
MRN 2611470
RIGHT carpal tunnel release (no imaging)
GRIFFIN
30 min
Images are opened on the room monitor 30 minutes before start. Schedule changes: surgeon to OR desk, ext. 4410
(staffed from 05:00; Sunday calls go to the surgeon on call).
```

## outbound\_and\_reports\_1206.xlsx

[Open the file](inputs/outbound_and_reports_1206.xlsx) · Excel workbook, 10 KB

**Sheet: Auto-forward log**

| PACS auto-forward log, 12/04/2026 15:50 to 12/06/2026 12:00 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Sent | StudyNo | PatientID | Accession | Destination | Objects | Result |
| 12/04/2026 16:07:00 | W003 | 2451554 | E26-120048 | PRAIRIE\_ARC | 3 | Success |
| 12/04/2026 16:18:30 | W005 | 2317858 | E26-120055 | PRAIRIE\_ARC | 4 | Success |
| 12/04/2026 16:27:30 | W006 | 2675333 | E26-120058 | PRAIRIE\_ARC | 3 | Success |
| 12/04/2026 16:36:52 | W008 | 2550264 | E26-120043 | PRAIRIE\_ARC | 412 | Success |
| 12/04/2026 16:39:44 | W009 | 2337987 | E26-120063 | PRAIRIE\_ARC | 3 | Success |
| 12/04/2026 16:52:20 | W011 | 2247760 | E26-120068 | PRAIRIE\_ARC | 3 | Success |
| 12/04/2026 17:10:36 | W013 | 2807478 | E26-120075 | PRAIRIE\_ARC | 3 | Success |
| 12/04/2026 17:18:21 | W014 | 2776886 | E26-120080 | PRAIRIE\_ARC | 3 | Success |
| 12/04/2026 17:22:31 | W015 | 2561113 | E26-118898 | PRAIRIE\_ARC | 119 | Success |
| 12/04/2026 17:26:43 | W016 | 2730480 | E26-120087 | PRAIRIE\_ARC | 3 | Success |
| 12/04/2026 17:35:07 | W017 | 2639544 | E26-120090 | PRAIRIE\_ARC | 3 | Success |
| 12/04/2026 17:47:33 | W019 | 2944821 | E26-120095 | PRAIRIE\_ARC | 4 | Success |
| 12/04/2026 18:10:57 | W023 | 2923386 | E26-120099 | PRAIRIE\_ARC | 3 | Success |
| 12/05/2026 08:10:34 | W031 | 2408363 | E26-120105 | PRAIRIE\_ARC | 3 | Success |
| 12/05/2026 08:34:09 | W036 | 2620348 | E26-120112 | PRAIRIE\_ARC | 2 | Success |
| 12/05/2026 08:47:43 | W038 | 2120004 | E26-120113 | PRAIRIE\_ARC | 3 | Success |
| 12/05/2026 09:04:34 | W041 | 2111129 | E26-120119 | PRAIRIE\_ARC | 3 | Success |
| 12/05/2026 09:12:33 | W042 | 2211032 | E26-120120 | PRAIRIE\_ARC | 3 | Success |
| 12/05/2026 09:23:35 | W044 | 2250033 | E26-120125 | PRAIRIE\_ARC | 3 | Success |
| 12/05/2026 09:29:21 | W045 | 2280270 | E26-120126 | PRAIRIE\_ARC | 4 | Success |
| 12/05/2026 09:50:38 | W049 | 2046692 | E26-118969 | KNEELINE | 842 | Success |
| 12/05/2026 09:51:13 | W049 | 2046692 | E26-118969 | PRAIRIE\_ARC | 842 | Success |
| 12/05/2026 10:17:37 | W053 | 2633376 | E26-120140 | PRAIRIE\_ARC | 3 | Success |
| 12/05/2026 10:27:37 | W054 | 2010705 | E26-120143 | PRAIRIE\_ARC | 3 | Success |
| 12/05/2026 10:48:31 | W059 | 2010705 | E26-120143 | PRAIRIE\_ARC | 3 | Success |
| 12/05/2026 11:23:21 | W063 | 2420451 | E26-120157 | PRAIRIE\_ARC | 3 | Success |
| 12/05/2026 11:30:49 | W065 | 2420451 | E26-120157 | PRAIRIE\_ARC | 3 | Success |
| 12/05/2026 11:39:48 | W066 | 2917882 | E26-119284 | PRAIRIE\_ARC | 96 | Success |
| 12/05/2026 12:09:03 | W070 | 2214629 | E26-120170 | PRAIRIE\_ARC | 3 | Success |
| 12/05/2026 12:12:10 | W071 | 2755472 | E26-120174 | PRAIRIE\_ARC | 3 | Success |
| 12/05/2026 12:44:57 | W075 | 2371772 | E26-120184 | PRAIRIE\_ARC | 3 | Success |
| 12/05/2026 13:46:20 | W083 | 2259955 | E26-120208 | PRAIRIE\_ARC | 3 | Success |
| 12/05/2026 14:00:54 | W084 | 2500235 | E26-120211 | PRAIRIE\_ARC | 3 | Success |
| 12/05/2026 14:19:30 | W086 | 2530426 | E26-120220 | PRAIRIE\_ARC | 3 | Success |
| 12/05/2026 14:45:19 | W092 | 2728527 | E26-120186 | PRAIRIE\_ARC | 2 | Success |
| 12/05/2026 14:47:33 | W098 | 2786792 | E26-120221 | PRAIRIE\_ARC | 3 | Success |

**Sheet: Report status**

| Report status for matched orders, 12/06/2026 12:00 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Accession | MRN | Patient | Exam | Status | Radiologist | Signed | Released to MyWalnutHollow portal |
| E26-120048 | 2451554 | RASMUSSEN, OWEN R | XR HIP W PELVIS 2-3V RIGHT | Final | ORTIZ, KWAME MD | 12/04/2026 17:54 | 12/04/2026 17:56 |
| E26-120055 | 2317858 | FITCH, MARLENE J | XR KNEE 4V WB LEFT | Unread |   |   |   |
| E26-120058 | 2675333 | PETERSON, DOUGLAS W | XR LUMBAR SPINE 3V | Final | ORTIZ, KWAME MD | 12/04/2026 17:52 | 12/04/2026 17:54 |
| E26-120043 | 2550264 | HOCKETT, GLENN S | CT ANKLE WO LEFT | Unread |   |   |   |
| E26-120063 | 2337987 | SCHOONOVER, SANDRA B | XR HIP W PELVIS 2-3V LEFT | Final | ORTIZ, KWAME MD | 12/04/2026 18:35 | 12/04/2026 18:37 |
| E26-120068 | 2247760 | NIELSEN, JAMES H | XR KNEE 3V LEFT | Unread |   |   |   |
| E26-120075 | 2807478 | FARRINGTON, MONICA S | XR SHOULDER 3V RIGHT | Final | ORTIZ, KWAME MD | 12/04/2026 18:41 | 12/04/2026 18:43 |
| E26-120080 | 2776886 | STRUVE, ISAAC M | XR SHOULDER 3V LEFT | Final | ORTIZ, KWAME MD | 12/04/2026 19:17 | 12/04/2026 19:19 |
| E26-118898 | 2561113 | ALVARADO, TERESA | MR SHOULDER WO LEFT | Unread |   |   |   |
| E26-120087 | 2730480 | SIEBERT, KURT B | XR LUMBAR SPINE 3V | Final | ORTIZ, KWAME MD | 12/04/2026 19:19 | 12/04/2026 19:21 |
| E26-120090 | 2639544 | TESDALL, RANDALL J | XR HIP W PELVIS 2-3V LEFT | Final | ORTIZ, KWAME MD | 12/04/2026 19:30 | 12/04/2026 19:32 |
| E26-120095 | 2944821 | ALDINGER, HEATHER E | XR KNEE 4V WB LEFT | Final | ORTIZ, KWAME MD | 12/04/2026 19:37 | 12/04/2026 19:39 |
| E26-120099 | 2923386 | GOODELL, FAITH R | XR HIP W PELVIS 2-3V LEFT | Unread |   |   |   |
| E26-120105 | 2408363 | IMHOFF, RACHEL R | XR ELBOW 3V RIGHT | Unread |   |   |   |
| E26-120112 | 2620348 | MOELLER, OLIVIA E | XR CLAVICLE 2V LEFT | Unread |   |   |   |
| E26-120113 | 2120004 | ABDI, SCOTT E | XR CERVICAL SPINE 3V | Unread |   |   |   |
| E26-120119 | 2111129 | SCHAEFER, NANCY L | XR SHOULDER 3V LEFT | Unread |   |   |   |
| E26-120120 | 2211032 | PAVELKA, LUIS T | XR KNEE 3V LEFT | Unread |   |   |   |
| E26-120125 | 2250033 | CALLOWAY, LORRAINE D | XR ANKLE 3V RIGHT | Unread |   |   |   |
| E26-120126 | 2280270 | EGGERS, RHONDA S | XR KNEE 3V RIGHT | Unread |   |   |   |
| E26-118969 | 2046692 | KESSLER, DONALD R | CT KNEE ROBOTIC PLAN WO RIGHT | Unread |   |   |   |
| E26-120140 | 2633376 | SORENSEN, BRETT D | XR ANKLE 3V RIGHT | Unread |   |   |   |
| E26-120143 | 2010705 | VANDER PLOEG, LINDA K | XR KNEE 3V RIGHT | Final | ORTIZ, KWAME MD | 12/05/2026 12:18 | 12/05/2026 12:20 |
| E26-120157 | 2420451 | MAPES, COLLEEN T | XR FOOT 3V RIGHT | Unread |   |   |   |
| E26-119284 | 2917882 | BECKWITH, ZACHARY C | MR LUMBAR SPINE WO | Unread |   |   |   |
| E26-120170 | 2214629 | KOWALCZYK, NADINE M | XR WRIST 3V RIGHT | Unread |   |   |   |
| E26-120174 | 2755472 | BAUMGART, MONICA | XR CERVICAL SPINE 3V | Unread |   |   |   |
| E26-120184 | 2371772 | YODER, FAITH A | XR FOOT 3V RIGHT | Unread |   |   |   |
| E26-120208 | 2259955 | RAMIREZ, DEREK L | XR CERVICAL SPINE 3V | Unread |   |   |   |
| E26-120211 | 2500235 | OLBERDING, RANDALL L | XR KNEE 3V LEFT | Unread |   |   |   |
| E26-120220 | 2530426 | GERDES, TYLER T | XR HAND 3V LEFT | Unread |   |   |   |
| E26-120186 | 2728527 | NIEBUHR, GLENN R | XR TIB FIB 2V LEFT | Unread |   |   |   |
| E26-120221 | 2786792 | REDFERN, SANDRA S | XR FOOT 3V LEFT | Unread |   |   |   |

## pacs\_series\_1204-1206.csv

[Open the file](inputs/pacs_series_1204-1206.csv) · CSV table, 30 KB

| StudyNo | SeriesNumber | Modality | SeriesDescription | BodyPart | Laterality | ViewPosition | Instances | FirstAcqTime | LastAcqTime | SeriesInstanceUID |
|---|---|---|---|---|---|---|---|---|---|---|
| W001 | 1 | DX | AP | CSPINE |   | AP | 1 | 15:58:23 | 15:58:23 | 1.3.6.1.4.1.99999.26.1.20261204155734.101.1 |
| W001 | 2 | DX | LAT | CSPINE |   | LAT | 1 | 15:59:17 | 15:59:17 | 1.3.6.1.4.1.99999.26.1.20261204155734.101.2 |
| W001 | 3 | DX | ODONTOID | CSPINE |   | ODONTOID | 1 | 16:00:10 | 16:00:10 | 1.3.6.1.4.1.99999.26.1.20261204155734.101.3 |
| W002 | 1 | DX | AP | LSPINE |   | AP | 1 | 16:01:08 | 16:01:08 | 1.3.6.1.4.1.99999.26.5.20261204155948.116.1 |
| W002 | 2 | DX | LAT | LSPINE |   | LAT | 1 | 16:02:04 | 16:02:04 | 1.3.6.1.4.1.99999.26.5.20261204155948.116.2 |
| W002 | 3 | DX | L5-S1 SPOT | LSPINE |   | L5-S1 SPOT | 1 | 16:02:59 | 16:02:59 | 1.3.6.1.4.1.99999.26.5.20261204155948.116.3 |
| W003 | 1 | DX | AP PELVIS | PELVIS | R | AP PELVIS | 1 | 16:03:35 | 16:03:35 | 1.3.6.1.4.1.99999.26.2.20261204160249.109.1 |
| W003 | 2 | DX | AP HIP | HIP | R | AP HIP | 1 | 16:04:16 | 16:04:16 | 1.3.6.1.4.1.99999.26.2.20261204160249.109.2 |
| W003 | 3 | DX | FROG LAT | HIP | R | FROG LAT | 1 | 16:04:58 | 16:04:58 | 1.3.6.1.4.1.99999.26.2.20261204160249.109.3 |
| W004 | 1 | CT | Topogram | LSPINE |   |   | 2 | 16:02:19 | 16:02:42 | 1.3.6.1.4.1.99999.26.3.20261204155819.186.1 |
| W004 | 2 | CT | L SP 2.0 B30 | LSPINE |   |   | 142 | 16:03:12 | 16:03:29 | 1.3.6.1.4.1.99999.26.3.20261204155819.186.2 |
| W004 | 3 | CT | L SP 2.0 BONE | LSPINE |   |   | 142 | 16:04:14 | 16:04:37 | 1.3.6.1.4.1.99999.26.3.20261204155819.186.3 |
| W004 | 4 | CT | SAG BONE | LSPINE |   |   | 48 | 16:05:17 | 16:05:40 | 1.3.6.1.4.1.99999.26.3.20261204155819.186.4 |
| W004 | 5 | CT | COR BONE | LSPINE |   |   | 44 | 16:06:00 | 16:06:23 | 1.3.6.1.4.1.99999.26.3.20261204155819.186.5 |
| W004 | 997 | OT | Dose Report |   |   |   | 1 | 16:07:38 | 16:07:38 | 1.3.6.1.4.1.99999.26.3.20261204155819.186.997 |
| W004 | 998 | SR | Radiation Dose SR |   |   |   | 1 | 16:07:40 | 16:07:40 | 1.3.6.1.4.1.99999.26.3.20261204155819.186.998 |
| W005 | 1 | DX | AP WB | KNEE | R | AP WB | 1 | 16:14:56 | 16:14:56 | 1.3.6.1.4.1.99999.26.1.20261204161405.102.1 |
| W005 | 2 | DX | PA FLEX WB | KNEE | R | PA FLEX WB | 1 | 16:15:44 | 16:15:44 | 1.3.6.1.4.1.99999.26.1.20261204161405.102.2 |
| W005 | 3 | DX | LAT | KNEE | R | LAT | 1 | 16:16:33 | 16:16:33 | 1.3.6.1.4.1.99999.26.1.20261204161405.102.3 |
| W005 | 4 | DX | SUNRISE | KNEE | R | SUNRISE | 1 | 16:17:32 | 16:17:32 | 1.3.6.1.4.1.99999.26.1.20261204161405.102.4 |
| W006 | 1 | DX | AP | LSPINE |   | AP | 1 | 16:22:19 | 16:22:19 | 1.3.6.1.4.1.99999.26.5.20261204162131.117.1 |
| W006 | 2 | DX | LAT | LSPINE |   | LAT | 1 | 16:22:51 | 16:22:51 | 1.3.6.1.4.1.99999.26.5.20261204162131.117.2 |
| W006 | 3 | DX | L5-S1 SPOT | LSPINE |   | L5-S1 SPOT | 1 | 16:23:36 | 16:23:36 | 1.3.6.1.4.1.99999.26.5.20261204162131.117.3 |
| W007 | 1 | DX | AP | ANKLE | R | AP | 1 | 16:24:43 | 16:24:43 | 1.3.6.1.4.1.99999.26.2.20261204162404.110.1 |
| W007 | 2 | DX | MORTISE | ANKLE | R | MORTISE | 1 | 16:25:11 | 16:25:11 | 1.3.6.1.4.1.99999.26.2.20261204162404.110.2 |
| W007 | 3 | DX | LAT | ANKLE | R | LAT | 1 | 16:26:06 | 16:26:06 | 1.3.6.1.4.1.99999.26.2.20261204162404.110.3 |
| W008 | 1 | CT | Topogram | ANKLE | L |   | 2 | 16:26:22 | 16:26:41 | 1.3.6.1.4.1.99999.26.3.20261204162222.187.1 |
| W008 | 2 | CT | ANKLE 0.6 BONE | ANKLE | L |   | 312 | 16:27:23 | 16:27:31 | 1.3.6.1.4.1.99999.26.3.20261204162222.187.2 |
| W008 | 3 | CT | SAG 2.0 | ANKLE | L |   | 44 | 16:27:56 | 16:28:15 | 1.3.6.1.4.1.99999.26.3.20261204162222.187.3 |
| W008 | 4 | CT | COR 2.0 | ANKLE | L |   | 52 | 16:28:46 | 16:29:05 | 1.3.6.1.4.1.99999.26.3.20261204162222.187.4 |
| W008 | 997 | OT | Dose Report |   |   |   | 1 | 16:30:20 | 16:30:20 | 1.3.6.1.4.1.99999.26.3.20261204162222.187.997 |
| W008 | 998 | SR | Radiation Dose SR |   |   |   | 1 | 16:30:22 | 16:30:22 | 1.3.6.1.4.1.99999.26.3.20261204162222.187.998 |
| W009 | 1 | DX | AP PELVIS | PELVIS | L | AP PELVIS | 1 | 16:34:10 | 16:34:10 | 1.3.6.1.4.1.99999.26.1.20261204163333.103.1 |
| W009 | 2 | DX | AP HIP | HIP | L | AP HIP | 1 | 16:35:05 | 16:35:05 | 1.3.6.1.4.1.99999.26.1.20261204163333.103.2 |
| W009 | 3 | DX | FROG LAT | HIP | L | FROG LAT | 1 | 16:35:36 | 16:35:36 | 1.3.6.1.4.1.99999.26.1.20261204163333.103.3 |
| W010 | 1 | DX | AP INT | SHOULDER | R | AP INT | 1 | 16:44:10 | 16:44:10 | 1.3.6.1.4.1.99999.26.5.20261204164330.118.1 |
| W010 | 2 | DX | AP EXT | SHOULDER | R | AP EXT | 1 | 16:44:39 | 16:44:39 | 1.3.6.1.4.1.99999.26.5.20261204164330.118.2 |
| W010 | 3 | DX | SCAP Y | SHOULDER | R | SCAP Y | 1 | 16:45:10 | 16:45:10 | 1.3.6.1.4.1.99999.26.5.20261204164330.118.3 |
| W011 | 1 | DX | AP | KNEE | L | AP | 1 | 16:46:14 | 16:46:14 | 1.3.6.1.4.1.99999.26.2.20261204164516.111.1 |
| W011 | 2 | DX | LAT | KNEE | L | LAT | 1 | 16:47:13 | 16:47:13 | 1.3.6.1.4.1.99999.26.2.20261204164516.111.2 |
| W011 | 3 | DX | SUNRISE | KNEE | L | SUNRISE | 1 | 16:48:08 | 16:48:08 | 1.3.6.1.4.1.99999.26.2.20261204164516.111.3 |
| W012 | 1 | DX | AP PELVIS | PELVIS | B | AP PELVIS | 1 | 16:53:11 | 16:53:11 | 1.3.6.1.4.1.99999.26.1.20261204165218.104.1 |
| W012 | 2 | DX | AP HIP | HIP | R | AP HIP | 1 | 16:53:50 | 16:53:50 | 1.3.6.1.4.1.99999.26.1.20261204165218.104.2 |
| W012 | 3 | DX | FROG LAT | HIP | R | FROG LAT | 1 | 16:54:35 | 16:54:35 | 1.3.6.1.4.1.99999.26.1.20261204165218.104.3 |
| W012 | 4 | DX | AP HIP | HIP | L | AP HIP | 1 | 16:55:19 | 16:55:19 | 1.3.6.1.4.1.99999.26.1.20261204165218.104.4 |
| W012 | 5 | DX | FROG LAT | HIP | L | FROG LAT | 1 | 16:55:47 | 16:55:47 | 1.3.6.1.4.1.99999.26.1.20261204165218.104.5 |
| W013 | 1 | DX | AP INT | SHOULDER | R | AP INT | 1 | 17:05:05 | 17:05:05 | 1.3.6.1.4.1.99999.26.2.20261204170410.112.1 |
| W013 | 2 | DX | AP EXT | SHOULDER | R | AP EXT | 1 | 17:05:55 | 17:05:55 | 1.3.6.1.4.1.99999.26.2.20261204170410.112.2 |
| W013 | 3 | DX | SCAP Y | SHOULDER | R | SCAP Y | 1 | 17:06:30 | 17:06:30 | 1.3.6.1.4.1.99999.26.2.20261204170410.112.3 |
| W014 | 1 | DX | AP INT | SHOULDER | L | AP INT | 1 | 17:14:23 | 17:14:23 | 1.3.6.1.4.1.99999.26.1.20261204171325.105.1 |
| W014 | 2 | DX | AP EXT | SHOULDER | L | AP EXT | 1 | 17:14:58 | 17:14:58 | 1.3.6.1.4.1.99999.26.1.20261204171325.105.2 |
| W014 | 3 | DX | SCAP Y | SHOULDER | L | SCAP Y | 1 | 17:15:36 | 17:15:36 | 1.3.6.1.4.1.99999.26.1.20261204171325.105.3 |
| W015 | 1 | MR | LOC | SHOULDER | L |   | 9 | 16:52:21 | 16:55:44 | 1.3.6.1.4.1.99999.26.4.20261204164821.188.1 |
| W015 | 2 | MR | AX PD FS | SHOULDER | L |   | 28 | 16:56:16 | 16:59:27 | 1.3.6.1.4.1.99999.26.4.20261204164821.188.2 |
| W015 | 3 | MR | COR PD FS | SHOULDER | L |   | 26 | 17:00:06 | 17:03:25 | 1.3.6.1.4.1.99999.26.4.20261204164821.188.3 |
| W015 | 4 | MR | SAG T2 FS | SHOULDER | L |   | 30 | 17:04:06 | 17:07:35 | 1.3.6.1.4.1.99999.26.4.20261204164821.188.4 |
| W015 | 5 | MR | COR T1 | SHOULDER | L |   | 26 | 17:08:21 | 17:12:19 | 1.3.6.1.4.1.99999.26.4.20261204164821.188.5 |
| W016 | 1 | DX | AP | LSPINE |   | AP | 1 | 17:23:06 | 17:23:06 | 1.3.6.1.4.1.99999.26.2.20261204172229.113.1 |
| W016 | 2 | DX | LAT | LSPINE |   | LAT | 1 | 17:23:48 | 17:23:48 | 1.3.6.1.4.1.99999.26.2.20261204172229.113.2 |

… (266 more rows in the original file)

## pacs\_studies\_1204-1206.csv

[Open the file](inputs/pacs_studies_1204-1206.csv) · CSV table, 18 KB

| StudyNo | Status | ExceptionReason | PatientName | PatientID | BirthDate | Sex | AccessionNumber | StudyDate | StudyTime | Modality | StationName | StudyDescription | SeriesCount | InstanceCount | Operator |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| W001 | EXCEPTION | No accession number | DYKSTRA^GLORIA^E | 2796058 | 19710124 | F |   | 20261204 | 15:57:34 | DX | DSMDR1 | C SPINE 3V | 3 | 3 | MWALLACE |
| W002 | EXCEPTION | Accession / patient ID disagree | JELINEK^BONNIE^D | 2239858 | 19630128 | F | E26-120050 | 20261204 | 15:59:48 | DX | ANKDR1 | L SPINE 3V | 3 | 3 | MROSE |
| W003 | MATCHED |   | RASMUSSEN^OWEN^R | 2451554 | 19710228 | M | E26-120048 | 20261204 | 16:02:49 | DX | DSMDR2 | XR HIP W PELVIS 2-3V RIGHT | 3 | 3 | NRIOS |
| W004 | EXCEPTION | Accession not found | EIKENBERRY^PAULA^L | 2159097 | 19530617 | F | E26-119488 | 20261204 | 15:58:19 | CT | DSMCT1 | CT L SPINE WO | 7 | 380 | KPAYNE |
| W005 | MATCHED |   | FITCH^MARLENE^J | 2317858 | 19531030 | F | E26-120055 | 20261204 | 16:14:05 | DX | DSMDR1 | XR KNEE 4V WB LEFT | 4 | 4 | MWALLACE |
| W006 | MATCHED |   | PETERSON^DOUGLAS^W | 2675333 | 19640927 | M | E26-120058 | 20261204 | 16:21:31 | DX | ANKDR1 | XR LUMBAR SPINE 3V | 3 | 3 | MROSE |
| W007 | EXCEPTION | Accession not found | POHLMAN^IRENE^T | 2334477 | 19550321 | F | E26-102056 | 20261204 | 16:24:04 | DX | DSMDR2 | ANKLE 3V R | 3 | 3 | NRIOS |
| W008 | MATCHED |   | HOCKETT^GLENN^S | 2550264 | 19530807 | M | E26-120043 | 20261204 | 16:22:22 | CT | DSMCT1 | CT ANKLE WO LEFT | 6 | 412 | KPAYNE |
| W009 | MATCHED |   | SCHOONOVER^SANDRA^B | 2337987 | 19501215 | F | E26-120063 | 20261204 | 16:33:33 | DX | DSMDR1 | XR HIP W PELVIS 2-3V LEFT | 3 | 3 | MWALLACE |
| W010 | EXCEPTION | No accession number | DAHL^SHIRLEY | 2952615 | 19490116 | F |   | 20261204 | 16:43:30 | DX | ANKDR1 | SHOULDER 3V R | 3 | 3 | MROSE |
| W011 | MATCHED |   | NIELSEN^JAMES^H | 2247760 | 19570314 | M | E26-120068 | 20261204 | 16:45:16 | DX | DSMDR2 | XR KNEE 3V LEFT | 3 | 3 | NRIOS |
| W012 | EXCEPTION | No accession number | POSTMA^GERALD^W | 2248061 | 19510626 | M |   | 20261204 | 16:52:18 | DX | DSMDR1 | HIP/PELVIS BIL | 5 | 5 | MWALLACE |
| W013 | MATCHED |   | FARRINGTON^MONICA^S | 2807478 | 19671114 | F | E26-120075 | 20261204 | 17:04:10 | DX | DSMDR2 | XR SHOULDER 3V RIGHT | 3 | 3 | NRIOS |
| W014 | MATCHED |   | STRUVE^ISAAC^M | 2776886 | 19610401 | M | E26-120080 | 20261204 | 17:13:25 | DX | DSMDR1 | XR SHOULDER 3V LEFT | 3 | 3 | MWALLACE |
| W015 | MATCHED |   | ALVARADO^TERESA | 2561113 | 19691201 | F | E26-118898 | 20261204 | 16:48:21 | MR | DSMMR1 | MR SHOULDER WO LEFT | 5 | 119 | KPAYNE |
| W016 | MATCHED |   | SIEBERT^KURT^B | 2730480 | 19590215 | M | E26-120087 | 20261204 | 17:22:29 | DX | DSMDR2 | XR LUMBAR SPINE 3V | 3 | 3 | NRIOS |
| W017 | MATCHED |   | TESDALL^RANDALL^J | 2639544 | 19740314 | M | E26-120090 | 20261204 | 17:30:30 | DX | ANKDR1 | XR HIP W PELVIS 2-3V LEFT | 3 | 3 | MROSE |
| W018 | EXCEPTION | Order cancelled | TEAGUE^WAYNE^O | 2228356 | 19600815 | M | E26-120091 | 20261204 | 17:31:31 | DX | DSMDR1 | KNEE WB 4V R | 4 | 4 | MWALLACE |
| W019 | MATCHED |   | ALDINGER^HEATHER^E | 2944821 | 19650715 | F | E26-120095 | 20261204 | 17:43:06 | DX | DSMDR2 | XR KNEE 4V WB LEFT | 4 | 4 | NRIOS |
| W020 | EXCEPTION | No accession number | VLAESK^RACHEL | 2224880 | 19590716 | F |   | 20261204 | 17:48:33 | DX | ANKDR1 | ANKLE 3V R | 3 | 3 | MROSE |
| W021 | EXCEPTION | No accession number | MCILRATH^ZACHARY^J | 2656112 | 19450518 | M |   | 20261204 | 17:50:17 | DX | DSMDR1 | KNEE WB 4V R | 4 | 4 | MWALLACE |
| W022 | EXCEPTION | No accession number | WESSLING^FRANCIS^R | 2322549 | 19491105 | M |   | 20261204 | 18:04:42 | DX | ANKDR1 | ANKLE 3V R | 3 | 3 | MROSE |
| W023 | MATCHED |   | GOODELL^FAITH^R | 2923386 | 19510304 | F | E26-120099 | 20261204 | 18:06:09 | DX | DSMDR2 | XR HIP W PELVIS 2-3V LEFT | 3 | 3 | NRIOS |
| W024 | EXCEPTION | No accession number | PHOMMACHANH^BRADLEY^B | 2971099 | 19790402 | M |   | 20261204 | 17:35:48 | MR | DSMMR1 | MR KNEE WO R | 6 | 169 | KPAYNE |
| W025 | EXCEPTION | No accession number | KLEINSCHMIDT^RUTH^E | 2963103 | 19550707 | F |   | 20261204 | 18:08:12 | DX | DSMDR1 | FOOT 3V L | 3 | 3 | MWALLACE |
| W026 | EXCEPTION | Patient not found | TEST^SERVICE | SVC-1204 | 19000101 | O |   | 20261204 | 18:22:00 | DX | ANKDR1 | SERVICE TEST | 1 | 1 | MROSE |
| W027 | EXCEPTION | Patient not found | QC^PHANTOM | QC-DSMDR1 | 19000101 | O |   | 20261205 | 07:41:00 | DX | DSMDR1 | DAILY QC | 3 | 3 | NRIOS |
| W028 | EXCEPTION | Patient not found | QC^PHANTOM | QC-DSMDR2 | 19000101 | O |   | 20261205 | 07:44:00 | DX | DSMDR2 | DAILY QC | 3 | 3 | MWALLACE |
| W029 | EXCEPTION | Patient not found | QC^PHANTOM | QC-ANKDR1 | 19000101 | O |   | 20261205 | 07:52:00 | DX | ANKDR1 | DAILY QC | 3 | 3 | MROSE |
| W030 | EXCEPTION | No accession number | HAROLD^BOELMAN | 2598067 | 19770518 | M |   | 20261205 | 08:03:23 | DX | DSMDR1 | TIB FIB 2V R | 2 | 2 | NRIOS |
| W031 | MATCHED |   | IMHOFF^RACHEL^R | 2408363 | 20060526 | F | E26-120105 | 20261205 | 08:05:12 | DX | DSMDR2 | XR ELBOW 3V RIGHT | 3 | 3 | MWALLACE |
| W032 | EXCEPTION | No accession number | TRAN^KELSEY^A |   | 19730708 | F |   | 20261205 | 08:06:24 | DX | ANKDR1 | HAND 3V R | 3 | 3 | MROSE |
| W033 | EXCEPTION | No accession number | ZELLER^BRADLEY^E | E26-120109 | 19630501 | M |   | 20261205 | 08:22:27 | DX | DSMDR1 | HAND 3V R | 3 | 3 | NRIOS |
| W034 | EXCEPTION | No accession number | NACHTIGAL^NEIL^B | 2846535 | 19680304 | M |   | 20261205 | 08:12:09 | CT | DSMCT1 | CT WRIST WO R | 6 | 304 | KPAYNE |
| W035 | EXCEPTION | Accession not found | REINHART^ALAN^A | 2686749 | 19690312 | M | E26-102110 | 20261205 | 08:23:35 | DX | DSMDR2 | FOOT 3V R | 3 | 3 | MWALLACE |
| W036 | MATCHED |   | MOELLER^OLIVIA^E | 2620348 | 20040828 | F | E26-120112 | 20261205 | 08:27:39 | DX | ANKDR1 | XR CLAVICLE 2V LEFT | 2 | 2 | MROSE |
| W037 | EXCEPTION | Accession / patient ID disagree | HAVERKAMP^HAROLD^R | 2538509 | 19650724 | M | E26-120116 | 20261205 | 08:40:31 | DX | DSMDR2 | KNEE 3V L | 3 | 3 | MWALLACE |
| W038 | MATCHED |   | ABDI^SCOTT^E | 2120004 | 19430210 | M | E26-120113 | 20261205 | 08:41:26 | DX | DSMDR1 | XR CERVICAL SPINE 3V | 3 | 3 | NRIOS |
| W039 | EXCEPTION | No accession number | HEFFRON^VERNON^T | 2412713 | 19440318 | M |   | 20261205 | 08:46:26 | DX | ANKDR1 | TIB FIB 2V R | 2 | 2 | MROSE |
| W040 | EXCEPTION | No accession number | BRUXVORT^DENISE | 2447059 | 19450207 | F |   | 20261205 | 08:58:24 | DX | DSMDR2 | SHOULDER 3V L | 3 | 3 | MWALLACE |
| W041 | MATCHED |   | SCHAEFER^NANCY^L | 2111129 | 19730127 | F | E26-120119 | 20261205 | 08:59:28 | DX | DSMDR1 | XR SHOULDER 3V LEFT | 3 | 3 | NRIOS |
| W042 | MATCHED |   | PAVELKA^LUIS^T | 2211032 | 20160817 | M | E26-120120 | 20261205 | 09:05:41 | DX | ANKDR1 | XR KNEE 3V LEFT | 3 | 3 | MROSE |
| W043 | EXCEPTION | No accession number | WICKHAM^SCOTT^C | 2364959 | 19270613 | M |   | 20261205 | 09:16:18 | DX | DSMDR2 | FINGER 3V L | 3 | 3 | MWALLACE |
| W044 | MATCHED |   | CALLOWAY^LORRAINE^D | 2250033 | 19410108 | F | E26-120125 | 20261205 | 09:18:09 | DX | DSMDR1 | XR ANKLE 3V RIGHT | 3 | 3 | NRIOS |
| W045 | MATCHED |   | EGGERS^RHONDA^S | 2280270 | 19590918 | F | E26-120126 | 20261205 | 09:24:21 | DX | ANKDR1 | XR KNEE 3V RIGHT | 4 | 4 | MROSE |
| W046 | EXCEPTION | No accession number | JASON^ZAHRADNIK | 2499754 | 20140103 | M |   | 20261205 | 09:34:35 | DX | DSMDR2 | TIB FIB 2V R | 2 | 2 | MWALLACE |
| W047 | EXCEPTION | No accession number | EBERSOLE^TAMMY^B |   | 19620112 | F |   | 20261205 | 09:37:14 | DX | DSMDR1 | SHOULDER 3V R | 3 | 3 | NRIOS |
| W048 | EXCEPTION | No accession number | MAHAFEY^ALAN | 2314050 | 19981115 | M |   | 20261205 | 09:43:05 | DX | ANKDR1 | SHOULDER 3V L | 3 | 3 | MROSE |
| W049 | MATCHED |   | KESSLER^DONALD^R | 2046692 | 19550322 | M | E26-118969 | 20261205 | 08:58:17 | CT | DSMCT1 | CT KNEE ROBOTIC PLAN WO RIGHT | 10 | 842 | KPAYNE |
| W050 | EXCEPTION | No accession number | FELDKAMP^LORRAINE^S | E26-120135 | 19431109 | F |   | 20261205 | 09:53:20 | DX | DSMDR2 | SHOULDER 3V L | 3 | 3 | MWALLACE |
| W051 | EXCEPTION | Accession not found | QUADE^KURT^K | 2339817 | 19571108 | M | E26-121036 | 20261205 | 10:02:20 | DX | ANKDR1 | ELBOW 3V L | 3 | 3 | MROSE |
| W052 | EXCEPTION | No accession number | HINRICHS^DALE^E | 2200204 | 19760129 | M |   | 20261205 | 10:04:39 | DX | DSMDR1 | SHOULDER 3V R | 3 | 3 | NRIOS |
| W053 | MATCHED |   | SORENSEN^BRETT^D | 2633376 | 19900308 | M | E26-120140 | 20261205 | 10:12:34 | DX | DSMDR2 | XR ANKLE 3V RIGHT | 3 | 3 | MWALLACE |
| W054 | MATCHED |   | VANDER PLOEG^LINDA^K | 2010705 | 19650517 | F | E26-120143 | 20261205 | 10:22:47 | DX | ANKDR1 | XR KNEE 3V RIGHT | 3 | 3 | MROSE |
| W055 | EXCEPTION | No accession number | HINRICHS^DALE^E | 2200204 | 19760129 | M |   | 20261205 | 10:28:11 | DX | DSMDR1 | SHOULDER ADD VIEW R | 1 | 1 | NRIOS |
| W056 | EXCEPTION | Accession / patient ID disagree | KOOPMAN^NANCY^B | 2508767 | 19580812 | F | E26-119767 | 20261205 | 10:20:31 | CT | DSMCT1 | CT ANKLE WO R | 6 | 394 | KPAYNE |
| W057 | EXCEPTION | No accession number | LANPHIER^TYLER^K | 2373993 | 20100907 | M |   | 20261205 | 10:31:39 | DX | DSMDR2 | KNEE 3V L | 3 | 3 | MWALLACE |
| W058 | EXCEPTION | No accession number | FRERICHS^DENNIS^T | 2283556 | 19450404 | M |   | 20261205 | 10:40:11 | DX | DSMDR1 | KNEE 3V R | 3 | 3 | NRIOS |
| W059 | MATCHED |   | VANDER PLOEG^LINDA^K | 2010705 | 19650517 | F | E26-120143 | 20261205 | 10:42:49 | DX | ANKDR1 | XR KNEE 3V RIGHT | 3 | 3 | MROSE |

… (39 more rows and more columns in the original file)

## patient\_index\_extract.csv

[Open the file](inputs/patient_index_extract.csv) · CSV table, 6 KB

| MRN | LastName | FirstName | MI | Suffix | DOB | Sex | FormerLastName | RecordStatus | MergedIntoMRN |
|---|---|---|---|---|---|---|---|---|---|
| 2120004 | Abdi | Scott | E |   | 1943-02-10 | M |   | Active |   |
| 2944821 | Aldinger | Heather | E |   | 1965-07-15 | F |   | Active |   |
| 2561113 | Alvarado | Teresa |   |   | 1969-12-01 | F |   | Active |   |
| 2489318 | Alvarado | Tomas |   |   | 1995-12-01 | M |   | Active |   |
| 2025584 | Barrientos | Hector |   |   | 1979-03-03 | M |   | Active |   |
| 2755472 | Baumgart | Monica |   |   | 1958-04-12 | F |   | Active |   |
| 2917882 | Beckwith | Zachary | C |   | 1976-11-15 | M |   | Active |   |
| 2390678 | Bergstrom | Marcus | E |   | 2006-07-19 | M |   | Active |   |
| 2598067 | Boelman | Harold | R |   | 1977-05-18 | M |   | Active |   |
| 2447059 | Bruxvoort | Denise | K |   | 1945-02-07 | F |   | Active |   |
| 2643794 | Burkhalter | Stacy | R |   | 1988-09-09 | F |   | Active |   |
| 2250033 | Calloway | Lorraine | D |   | 1941-01-08 | F |   | Active |   |
| 2012473 | Carstens | Wendy | B |   | 1962-11-05 | F |   | Active |   |
| 2417560 | Carstens | William | B |   | 1960-02-25 | M |   | Active |   |
| 2584919 | Castellanos | Ines |   |   | 1986-06-16 | F |   | Active |   |
| 2595498 | Christofferson | Philip | D |   | 1986-04-14 | M |   | Active |   |
| 2952615 | Dahl | Shirley | F |   | 1949-01-16 | F |   | Merged | 2928510 |
| 2881062 | Delgado | Bonnie | R |   | 1974-01-19 | F |   | Active |   |
| 2440946 | Dierks | Heather | T |   | 1985-10-16 | F |   | Active |   |
| 2796058 | Dykstra | Gloria | E |   | 1971-01-24 | F |   | Active |   |
| 2409165 | Ebersole | Tammy | B |   | 1962-01-12 | F |   | Active |   |
| 2280270 | Eggers | Rhonda | S |   | 1959-09-18 | F |   | Active |   |
| 2159097 | Eikenberry | Paula | L |   | 1953-06-17 | F |   | Active |   |
| 2079485 | Espinoza | Rafael | G |   | 2009-02-25 | M |   | Active |   |
| 2807478 | Farrington | Monica | S |   | 1967-11-14 | F |   | Active |   |
| 2551120 | Feldkamp | Lorraine | S |   | 1943-11-09 | F |   | Active |   |
| 2317858 | Fitch | Marlene | J |   | 1953-10-30 | F |   | Active |   |
| 2592972 | Fitch | Martin | J |   | 1950-05-05 | M |   | Active |   |
| 2283556 | Frerichs | Dennis | T |   | 1945-04-04 | M |   | Active |   |
| 2094190 | Garrity | Phillip |   |   | 1945-04-13 | M |   | Active |   |
| 2254260 | Garrity | Phyllis | V |   | 1947-10-10 | F |   | Active |   |
| 2530426 | Gerdes | Tyler | T |   | 1943-09-19 | M |   | Active |   |
| 2923386 | Goodell | Faith | R |   | 1951-03-04 | F |   | Active |   |
| 2127473 | Grimm | Patricia | A |   | 1956-12-13 | F |   | Active |   |
| 2841380 | Grimm | Patrick | A |   | 1984-01-31 | M |   | Active |   |
| 2779583 | Hadzic | Eric | D |   | 1966-05-04 | M |   | Active |   |
| 2538590 | Haverkamp | Harold | R |   | 1965-07-24 | M |   | Active |   |
| 2412713 | Heffron | Vernon | T |   | 1944-03-18 | M |   | Active |   |
| 2200204 | Hinrichs | Dale | E |   | 1976-01-29 | M |   | Active |   |
| 2550264 | Hockett | Glenn | S |   | 1953-08-07 | M |   | Active |   |
| 2325518 | Holcomb | Trevor | S |   | 1999-01-12 | M |   | Active |   |
| 2347637 | Huisman | Carter | N |   | 1997-10-12 | M |   | Active |   |
| 2017602 | Huisman | Carter | T |   | 1958-10-01 | M |   | Active |   |
| 2408363 | Imhoff | Rachel | R |   | 2006-05-26 | F |   | Active |   |
| 2564543 | Ingersoll | Melissa | D |   | 1981-12-22 | F |   | Active |   |
| 2239588 | Jelinek | Bonnie | D |   | 1963-01-28 | F |   | Active |   |
| 2801044 | Kessler | Dawn | M |   | 1961-04-02 | F |   | Active |   |
| 2046692 | Kessler | Donald | R |   | 1955-03-22 | M |   | Active |   |
| 2828743 | Kinnick | Luis | L |   | 1978-02-26 | M |   | Active |   |
| 2963103 | Kleinschmidt | Ruth | E |   | 1955-07-07 | F |   | Active |   |
| 2663447 | Klocke | Faith | B |   | 1974-11-13 | F |   | Active |   |
| 2508677 | Koopman | Nancy | B |   | 1958-08-12 | F |   | Active |   |
| 2214629 | Kowalczyk | Nadine | M |   | 1971-07-14 | F |   | Active |   |
| 2373993 | Lanphier | Tyler | K |   | 2010-09-07 | M |   | Active |   |
| 2603067 | Lenertz | Kurt |   |   | 1946-10-05 | M |   | Active |   |
| 2137193 | Lindgren | Joan |   |   | 1944-06-11 | F |   | Active |   |
| 2516109 | Lindgren | Joanne | P |   | 1963-04-19 | F |   | Active |   |
| 2828887 | Lindqvist | Amy | L |   | 1992-05-27 | F |   | Merged | 2830997 |
| 2929914 | Maddox | Owen | J |   | 1986-10-13 | M |   | Active |   |

… (57 more rows in the original file)
