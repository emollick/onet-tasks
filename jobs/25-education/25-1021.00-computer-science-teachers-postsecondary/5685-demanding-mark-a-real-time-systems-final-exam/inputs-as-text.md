# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CCA-ACA-07\_Grading\_Standards.pdf

[Open the file](inputs/CCA-ACA-07_Grading_Standards.pdf) · PDF, 67 KB

```
--- page 1 of 2 ---
CCA-ACA-07 Examination Grading Standards, rev. 5
Page 1
Examination Grading Standards
College of Computing and Avionics  |  CCA-ACA-07, revision 5  |  In force from August 17, 2026  |  Owner: Department
Chairs
1. Scope
These standards apply to every final examination in the College. The person who assigns the final
mark is the examiner, whether or not they taught the course.
2. Awarding marks
2.1 Marks are whole numbers, awarded part by part on the rubric in the instructor's marking key.
Every part of every script gets a mark. An unanswered part gets 0.
2.2 Marks are awarded for correct work. A sound method that the key does not show earns the
same marks as the one that it does.
2.3 An error costs marks once, at the point where it is made. Later work that follows correctly from
it, including any conclusion, earns full marks for the later part.
2.4 A candidate who misreads a given value loses 2 marks in that question. The rest of the question
is marked on the value used.
2.5 Crossed-out work is ignored. If two answers are left standing, the first is marked.
2.6 Output from automatic graders is evidence for the examiner. It carries no marks of its own.
3. Corrections issued during an examination
3.1 A correction applies to a candidate only if it was given in that candidate's room while the
candidate was still sitting.
3.2 All other candidates are marked on the paper as printed, and lose nothing by it.
3.3 Invigilators record the wording and time of any correction in the room log.
4. First and second marking
4.1 A first mark is provisional. The second marker marks the script afresh and enters their own
mark, which stands.
4.2 Every part where the second mark differs from the first is listed in the workbook with both
marks and the reason.
5. Feedback to candidates
5.1 Each candidate receives written feedback, released as written. It is headed with the candidate
number and gives the mark for each question.
5.2 Wherever marks were lost, the feedback says what was wrong and what the answer needed at
that point. Remarks must be specific to the script.
5.3 Feedback is addressed to the candidate. It does not mention other candidates, first marks,
members of staff, or any matter still open.
5.4 A page for each candidate is usual.

--- page 2 of 2 ---
CCA-ACA-07 Examination Grading Standards, rev. 5
Page 2
6. Examination hurdle
6.1 In courses numbered 4000 and above, a candidate must score at least 60 of 100 on the final
examination to pass the course. The hurdle is applied to the mark before any scaling.
6.2 The examiner names every candidate below the hurdle to the Chair when the marks are
handed over.
7. Academic integrity
7.1 The examiner marks each script on its merits. Marks are never lowered, withheld or annotated
because of a suspicion.
7.2 Where scripts share features that independent work would not be expected to produce, the
examiner writes to the Academic Integrity Officer, Dr. Carolyn Russell. The note sets out the
evidence, including anything that points the other way. It does not state a finding.
7.3 The note is a separate document and is confidential to the Officer. Other papers may say that a
referral has been made, but not whom or what it concerns.
7.4 Work that follows permitted course material is not evidence of misconduct.
8. Handing over
8.1 The examiner gives the Chair the completed workbook, the feedback and a memo that the
Chair can sign. The memo states any departure from the marking key and its effect on marks.
```

## CS4470\_Final\_Exam\_F2026.pdf

[Open the file](inputs/CS4470_Final_Exam_F2026.pdf) · PDF, 109 KB

```
--- page 1 of 4 ---
CS 4470 Final Examination, Fall 2026
Page 1
CS 4470 Real-Time and Concurrent Systems
Final Examination, Fall 2026  |  Thursday, December 10, 2026, 9:00 a.m.  |  3 hours  |  100 points
College of Computing and Avionics, Tamiami Aeronautical University  |  Instructor: Dr. Richard Mensah
Answer all five questions in the exam client. Enter your candidate number only, not your name.
Show your working: a bare result earns little. A reference sheet is on the last page. You may bring a
calculator and one printed copy of the Lab 7 handout. All times are in milliseconds.
Question 1. Fixed priorities with shared resources (24 points)
Four independent periodic tasks share one processor under preemptive fixed-priority scheduling
with the priority ceiling protocol. Each deadline equals the period and priorities are rate
monotonic, so τ1 has the highest priority, P1, and τ4 the lowest, P4. Two resources, R1 and R2, are
each guarded by a semaphore. Critical sections are not nested, each job enters each of its sections
once, and section lengths are already included in C. Ignore overheads and release jitter. No task
suspends itself. Count the full length of a section as blocking time.
Task
C
T = D
Section on R1
Section on R2
τ1
9
24
2
none
τ2
14
36
none
none
τ3
11
120
3
4
τ4
19
250
5
7
(a) State the priority ceiling of each resource. [4]
(b) Find the worst-case blocking time Bi of each task. [8]
(c) Find the worst-case response time Ri of each task, showing the iterations. [8]
(d) State whether every deadline is guaranteed. Then suppose τ4's section on R1 had length x
instead of 5, with everything else, including C of τ4, unchanged. What is the greatest whole
number x for which every deadline is guaranteed? [4]
Question 2. A telemetry frame queue (20 points)
Write, in C with POSIX threads, a bounded first-in first-out queue of telemetry frames. Give the type
fq_t and these functions:
void fq_init(fq_t *q);
void fq_put (fq_t *q, const frame_t *f, int n);          /* 1 <= n <= CAP */
int  fq_get (fq_t *q, frame_t *out, int timeout_ms);     /* 0, or -1 on timeout */
Any number of threads may call fq_put and fq_get at the same time. frame_t and CAP are defined for
you.
R1. The queue never holds more than CAP frames. No frame is lost or duplicated, and frames
leave in the order they were stored.
R2. fq_put waits until it can store all n frames, then stores them as one unbroken run. Frames
from another call never appear among them.
R3. A caller that has to wait sleeps. It does not poll.
R4. No caller stays blocked while the queue's present contents would allow its own request to be
met, whatever other callers are waiting for.

--- page 2 of 4 ---
CS 4470 Final Examination, Fall 2026
Page 2
R5. fq_get waits at most timeout_ms, measured from the call. It returns -1 only if the queue is
empty when the time runs out. Otherwise it stores one frame in *out and returns 0.
Assume that every header you need is included, condition variables use CLOCK_REALTIME, no
signal handlers are installed, and library calls given valid arguments fail only by timing out.
Question 3. Earliest deadline first (18 points)
Four independent preemptive periodic tasks are all released together at time 0 and scheduled by
EDF on one processor.
Task
C
T
D
τ1
1
6
5
τ2
3
12
8
τ3
7
30
24
τ4
7
30
23
(a) Compute the processor utilization and say exactly what it tells you about schedulability here.
[4]
(b) Give a limit L such that only absolute deadlines up to L need to be examined. Justify it. [4]
(c) Evaluate the processor demand h(t) as far as you need to settle the matter. [6]
(d) Is the set schedulable by EDF? If it is not, give an absolute deadline by which demand exceeds
the time available. [4]
Question 4. True or false (20 points)
For each statement say whether it is true or false, then prove it or give a counterexample.
Counterexamples must have numbers or an explicit sequence of events. [5 each]
(i) Independent periodic tasks run under preemptive fixed-priority scheduling on one processor.
Deadlines may be longer than periods, and total utilization is at most 1. If all tasks are first
released together at time 0, then the longest response time of each task is always that of its
first job.
(ii) On one processor, the basic priority inheritance protocol makes deadlock impossible.
(iii) On one processor, jobs with fixed release times run under non-preemptive fixed-priority
scheduling, and whenever the processor is free the highest-priority waiting job starts at once. If
every deadline is met when all jobs run for their full worst-case execution times, then every
deadline is also met when some jobs finish early.
(iv) Independent periodic tasks with deadlines equal to periods run preemptively on one processor,
and each period divides every longer period. Rate-monotonic scheduling meets all deadlines if
and only if total utilization is at most 1.

--- page 3 of 4 ---
CS 4470 Final Examination, Fall 2026
Page 3
Question 5. A cyclic executive (18 points)
A flight data logger runs four periodic tasks, all first released at time 0, from a static table.
Deadlines equal periods.
Task
C
T = D
τ1
2
10
τ2
3
15
τ3
5
30
τ4
9
60
The dispatcher runs only at frame boundaries. A job may be placed in a frame only if it has been
released by the time the frame starts, and its deadline must not fall before the frame ends. Jobs of
τ1, τ2 and τ3 must each run whole inside a single frame. τ4 may be cut into at most three slices of
whole milliseconds, placed in different frames.
(a) List every whole-millisecond frame size that satisfies the three frame-size conditions. (For the
first condition, use only the tasks that cannot be cut.) Show the conditions. [6]
(b) Choose one of your frame sizes and give a complete table for one hyperperiod, showing what
runs in each frame. [12]

--- page 4 of 4 ---
CS 4470 Final Examination, Fall 2026
Page 4
Reference sheet
Response time with blocking. Iterate from R = Ci + Bi until the value repeats:
R = C_i + B_i + sum over higher-priority j of ceil(R / T_j) * C_j
Processor demand. Work that is both released and due in [0, t]:
h(t) = sum over i of max(0, floor((t - D_i) / T_i) + 1) * C_i
Limits on the interval for EDF. With U < 1, either of these may be used:
L_a = max( D_1, ..., D_n,  sum of (T_i - D_i) * U_i  /  (1 - U) )
L_b = the first time the processor falls idle after a simultaneous release
Cyclic executive frame size f, hyperperiod H:
1.  f >= the longest piece of work placed in a frame
2.  f divides H
3.  2f - gcd(T_i, f) <= D_i   for every task
```

## CS4470\_Final\_Marking\_Key.docx

[Open the file](inputs/CS4470_Final_Marking_Key.docx) · Word document, 39 KB

#### CS 4470 Final Examination, Fall 2026: marking key

R. Mensah. For examiners only. Maximum 100: Q1 24, Q2 20, Q3 18, Q4 20, Q5 18.

##### Question 1 (24)

[TABLE]

##### Question 2 (20)

Mark the code by reading it against R1 to R5. Any design that meets them is acceptable. Do not mark layout, naming or comments, and ignore trivial syntax slips.

| **Item**          | **Full marks**                                                                                                                       | **Less than full**                                                                                                              | **Marks** |
|-------------------|--------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------|-----------|
| Locking           | Shared state is touched only under protection, which is released on every path                                                       | 1 if one path fails; 0 otherwise                                                                                                | 3         |
| Waiting (R3)      | In both functions a waiting caller sleeps and re-tests its own condition each time it wakes                                          | 2 for each function                                                                                                             | 4         |
| Unbroken run (R2) | The n frames of one call are always adjacent in the queue                                                                            | 0 if any schedule can break a run                                                                                               | 3         |
| Wake-ups (R4)     | After fq_put and after fq_get, every caller whose request can now be met gets to run                                                 | 2 if this holds after only one of the two; 0 if after neither, or if callers can reach a state from which none can ever proceed | 5         |
| Time limit (R5)   | Absolute limit fixed once per call (2). Valid timespec for every start time (1). Returns -1 only if the queue is empty at expiry (2) | as shown                                                                                                                        | 5         |

##### Question 3 (18)

| **Part** | **Answer**                                                                                                                             | **Marks**                                                                                      |
|----------|----------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------|
| \(a\)    | U = 53/60 = 0.883. U ≤ 1 is necessary, but with D \< T it is not sufficient.                                                           | 4: 2 for U, 2 for what it means                                                                |
| \(b\)    | La = 6.533 / 0.1167 = 56. The synchronous busy period, 24, is equally good.                                                            | 4\. 2 if the method is valid but the value is wrong. 0 if the limit has no valid justification |
| \(c\)    | h(5)=1, h(8)=4, h(11)=5, h(14)=12, h(17)=13, h(20)=16, h(23)=24. A violation at any deadline settles it, so nothing further is needed. | 6\. Take off 1 for each wrong value of h. 0 if no demand is evaluated                          |
| \(d\)    | Not schedulable: h(23) = 24 \> 23.                                                                                                     | 4: 2 for the verdict, 2 for the supporting deadline or comparison                              |

##### Question 4 (20)

For each statement: 1 for the correct verdict and 4 for the proof or counterexample. No marks for the argument if the verdict is wrong.

A counterexample earns its 4 only if it satisfies every condition in the statement, could actually occur, and does show the failure. Otherwise it earns 0. Take off 1 for a numerical slip that leaves the example working. A bare assertion or a named result offered without an example earns 0.

| **Statement** | **Verdict** | **Typical argument**                                                                                                                                                                             |
|---------------|-------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| \(i\)         | False       | C = (26, 62), T = (70, 100): responses of the second task are 114, 102, 116, 104, 118, ... Other sets are fine.                                                                                  |
| \(ii\)        | False       | Two tasks take two locks in opposite orders and each holds one.                                                                                                                                  |
| \(iii\)       | False       | An early finish lets a long low-priority job start just before an urgent job is released.                                                                                                        |
| \(iv\)        | True        | Necessary: U \> 1 overloads the processor. Sufficient: demand of levels 1 to i over Ti is exactly Ti(U1 + ... + Ui) ≤ Ti. 2 of the 4 if only one direction is argued. An example is not a proof. |

##### Question 5 (18)

[TABLE]

## CS4470\_Final\_Marks.xlsx

[Open the file](inputs/CS4470_Final_Marks.xlsx) · Excel workbook, 11 KB

**Sheet: Scores**

| CS 4470 Final Examination, Fall 2026: marks |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Candidate | 1a | 1b | 1c | 1d | Q1 | 2 Locking | 2 Waiting | 2 Run | 2 Wake-ups | 2 Time limit | Q2 | 3a | 3b | 3c | 3d |
| Maximum | 4 | 8 | 8 | 4 | 24 | 3 | 4 | 3 | 5 | 5 | 20 | 4 | 4 | 6 | 4 |
| 20418 |   |   |   |   | 0 |   |   |   |   |   | 0 |   |   |   |   |
| 20733 |   |   |   |   | 0 |   |   |   |   |   | 0 |   |   |   |   |
| 21056 |   |   |   |   | 0 |   |   |   |   |   | 0 |   |   |   |   |
| 21397 |   |   |   |   | 0 |   |   |   |   |   | 0 |   |   |   |   |
| 21562 |   |   |   |   | 0 |   |   |   |   |   | 0 |   |   |   |   |
| 22081 |   |   |   |   | 0 |   |   |   |   |   | 0 |   |   |   |   |
| 22340 |   |   |   |   | 0 |   |   |   |   |   | 0 |   |   |   |   |
| 22695 |   |   |   |   | 0 |   |   |   |   |   | 0 |   |   |   |   |
| 23014 |   |   |   |   | 0 |   |   |   |   |   | 0 |   |   |   |   |
| 23377 |   |   |   |   | 0 |   |   |   |   |   | 0 |   |   |   |   |
| 23608 |   |   |   |   | 0 |   |   |   |   |   | 0 |   |   |   |   |
| 23951 |   |   |   |   | 0 |   |   |   |   |   | 0 |   |   |   |   |

… (more columns in the original file)

**Sheet: Q1 first marks**

| Question 1 first marks, C. Walsh, 2026-12-11. Marked against the key. |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Candidate | 1a | 1b | 1c | 1d | Q1 | Remark |
| 20418 | 4 | 6 | 6 | 0 | 16 | B2 and R2 not as key. Verdict and x not as key |
| 20733 | 4 | 8 | 8 | 4 | 24 |   |
| 21056 | 4 | 2 | 2 | 0 | 8 | Adds sections. Only B4 and R4 as key |
| 21397 | 4 | 6 | 5 | 0 | 15 | B2, R2 not as key. R4 stops one step early |
| 21562 | 4 | 8 | 8 | 2 | 22 | x not as key |
| 22081 | 4 | 6 | 6 | 0 | 16 | B2 and R2 not as key. Says no x works |
| 22340 | 4 | 6 | 5 | 0 | 15 | B2, R2 not as key. R3 stops early |
| 22695 | 4 | 8 | 8 | 4 | 24 | Clear |
| 23014 | 4 | 6 | 6 | 0 | 16 | B2 and R2 not as key. Verdict and x not as key |
| 23377 | 4 | 6 | 6 | 2 | 18 | B2 and R2 not as key. No x given |
| 23608 | 4 | 6 | 6 | 0 | 16 | B2 and R2 not as key. Verdict and x not as key |
| 23951 | 4 | 8 | 8 | 4 | 24 | Good working in (d) |

**Sheet: Changes to first marks**

| Candidate | Part | First mark | Second mark | Reason |
|---|---|---|---|---|

## CS4470\_Final\_Responses.pdf

[Open the file](inputs/CS4470_Final_Responses.pdf) · PDF, 151 KB

```
--- page 1 of 32 ---
CS 4470 Final, response export 2026-12-10
Page 1
CS 4470 Final Examination: response export
Exam client export  |  Term: Fall 2026  |  Exam date: 2026-12-10  |  Exported 2026-12-10 13:26  |  12 responses
Responses are shown exactly as typed, in candidate-number order. Names are withheld until marks
are released.
Candidate
Submitted
Candidate
Submitted
20418
11:38
22340
11:51
20733
11:57
22695
11:22
21056
11:59
23014
11:49
21397
12:54
23377
12:41
21562
11:44
23608
11:55
22081
10:31
23951
11:46

--- page 2 of 32 ---
CS 4470 Final, response export 2026-12-10
Page 2
Candidate 20418
Submitted 11:38, December 10, 2026
Question 1
(a) R1 is used by τ1, τ3, τ4 so its ceiling is P1. R2 is used by τ3, τ4 so its ceiling is P3.
(b) A task can be blocked once, by a lower-priority section whose ceiling is at or above its own
priority.
  B1 = max(3, 5) = 5      R1 sections of τ3 and τ4
  B2 = max(3, 5) = 5      τ2 has no resources but when τ1 waits for R1 the holder runs at P1, above τ2
  B3 = max(5, 7) = 7      τ4 on R1 or R2
  B4 = 0
(c)
  R1 = 9 + 5 = 14
  R2: 19 -> 28 -> 14+5+2*9 = 37 -> 37
  R3: 18 -> 41 -> 64 -> 73 -> 96 -> 11+7+4*9+3*14 = 96
  R4: 19 -> 53 -> 85 -> 108 -> 117 -> 131 -> 151 -> 174 -> 183 -> 197 -> 206 -> 206
(d) No. R2 = 37 > 36, the others are fine.
With length x: B2 = max(3, x). For x = 4, R2 = 14+4+18 = 36, just meets. x = 5 gives 37. τ1 has 13, τ3
unchanged (B3 is still 7).
Greatest x = 4.

--- page 3 of 32 ---
CS 4470 Final, response export 2026-12-10
Page 3
Question 2
typedef struct {
    frame_t buf[CAP];
    int head, count;
    pthread_mutex_t m;
    pthread_cond_t space, data;
} fq_t;
void fq_init(fq_t *q) {
    q->head = q->count = 0;
    pthread_mutex_init(&q->m, NULL);
    pthread_cond_init(&q->space, NULL);
    pthread_cond_init(&q->data, NULL);
}
void fq_put(fq_t *q, const frame_t *f, int n) {
    pthread_mutex_lock(&q->m);
    while (CAP - q->count < n)
        pthread_cond_wait(&q->space, &q->m);
    for (int i = 0; i < n; i++)
        q->buf[(q->head + q->count + i) % CAP] = f[i];
    q->count += n;
    pthread_mutex_unlock(&q->m);
    pthread_cond_broadcast(&q->data);     /* after unlock on purpose */
}
int fq_get(fq_t *q, frame_t *out, int timeout_ms) {
    struct timespec t;
    int rc = 0;
    clock_gettime(CLOCK_REALTIME, &t);
    t.tv_sec  += timeout_ms / 1000;
    t.tv_nsec += (timeout_ms % 1000) * 1000000L;
    if (t.tv_nsec >= 1000000000L) { t.tv_sec++; t.tv_nsec -= 1000000000L; }
    pthread_mutex_lock(&q->m);
    while (q->count == 0 && rc != ETIMEDOUT)
        rc = pthread_cond_timedwait(&q->data, &q->m, &t);
    if (q->count == 0) { pthread_mutex_unlock(&q->m); return -1; }
    *out = q->buf[q->head];
    q->head = (q->head + 1) % CAP;
    q->count--;
    pthread_mutex_unlock(&q->m);
    pthread_cond_broadcast(&q->space);
    return 0;
}
Question 3
(a) U = 1/6 + 3/12 + 7/30 + 7/30 = 53/60 = 0.883. That is needed but with D < T it is not enough.
(b) Synchronous busy period: 18 -> 21 -> 24 -> 4+6+7+7 = 24. Only deadlines up to L = 24 matter.
(c) Working backwards from L (Zhang and Burns). Largest deadline below 24 is 23.
  h(23) = 4*1 + 2*3 + 7 + 7 = 24
(d) 24 > 23 so not schedulable. 24 ms of work has to be finished by t = 23.

--- page 4 of 32 ---
CS 4470 Final, response export 2026-12-10
Page 4
Question 4
(i) False. τ1: C=3, T=8. τ2: C=8, T=13. U = 0.990. Released together, τ2's first job finishes at 8+2*3 =
14. The second has finished when w = 16+3*ceil(w/8), w = 28, response 28-13 = 15. Third: 24+3*ceil(w/8)
= 39, response 13. The longest is the second job, not the first.
(ii) False. Low locks A. High preempts and locks B, then asks for A and blocks. Low inherits High's
priority, runs, and asks for B, which High holds. Each waits for the other. Inheritance changes who
runs, not what they hold.
(iii) False. Priorities M > L, H highest. M: released 0, C=4, D=10. H: released 3, C=2, D=4 (so by 7).
L: released 0, C=5, D=12.
  full WCET: M 0-4, H 4-6, L 6-11. All met.
  M takes only 2: M 0-2, L 2-7, H 7-9. H misses 7.
(iv) True. Take the critical instant. The work that τi and everything above it release in [0, Ti) is the
sum of Cj * Ti/Tj, exact because Tj divides Ti. That equals Ti times the utilization of those tasks, at
most Ti, so the first job of τi is done by Ti. The first job is the worst case, so every deadline is met
under RM.
Question 5
(a) H = 60. Need f dividing 60, f >= 5 (τ3), and 2f - gcd(T,f) <= D.
  f=5:  τ1 10-5=5, τ2 10-5=5, τ3 5, τ4 5             ok
  f=6:  τ1 12-2=10, τ2 12-3=9, τ3 12-6=6, τ4 6       ok
  f=10: τ1 20-10=10, τ2 20-5=15, τ3 10, τ4 10        ok
  f=12: τ1 24-2=22 > 10                              no
  f=15, 20, 30, 60: τ1 fails as well
Sizes: 5, 6, 10.
(b) f = 6, ten frames
  frame  1  [ 0, 6)   τ1 (2), τ2 (3)     total 5
  frame  2  [ 6,12)   τ3 (5)     total 5
  frame  3  [12,18)   τ1 (2), τ4 slice (4)     total 6
  frame  4  [18,24)   τ2 (3), τ4 slice (3)     total 6
  frame  5  [24,30)   τ1 (2), τ4 slice (2)     total 4
  frame  6  [30,36)   τ1 (2), τ2 (3)     total 5
  frame  7  [36,42)   τ3 (5)     total 5
  frame  8  [42,48)   τ1 (2)     total 2
  frame  9  [48,54)   τ2 (3)     total 3
  frame 10  [54,60)   τ1 (2)     total 2

--- page 5 of 32 ---
CS 4470 Final, response export 2026-12-10
Page 5
Candidate 20733
Submitted 11:57, December 10, 2026
Question 1
(a) ceil(R1) = P1 (highest user is τ1)
    ceil(R2) = P3 (highest user is τ3)
(b) B1 = max{3, 5} = 5, from τ4 holding R1
    B2 = 0. τ2 requests neither R1 nor R2, so there is never anything for it to wait for
    B3 = max{5, 7} = 7, from τ4 holding R2
    B4 = 0, lowest priority
(c) R1 = 14
    R2 = 14 + 0 + ceil(R/24)*9:   14, 23, 23        R2 = 23
    R3 = 11 + 7 + ceil(R/24)*9 + ceil(R/36)*14:   18, 41, 64, 73, 96, 96        R3 = 96
    R4 = 19 + ceil(R/24)*9 + ceil(R/36)*14 + ceil(R/120)*11:
         19, 53, 85, 108, 117, 131, 151, 174, 183, 197, 206, 206        R4 = 206
(d) 14 <= 24, 23 <= 36, 96 <= 120, 206 <= 250. Yes, all guaranteed.
    If the R1 section of τ4 is x then B1 = max(3,x), B3 = max(7,x).
    τ1: 9 + x <= 24 -> x <= 15
    τ3: x = 10 gives R3 = 108. x = 11 gives 132 > 120.
    So the greatest length is x = 10.

--- page 6 of 32 ---
CS 4470 Final, response export 2026-12-10
Page 6
Question 2
typedef struct {
    frame_t slot[CAP];
    int in, out, used;
    pthread_mutex_t lock;
    pthread_cond_t not_full;
    pthread_cond_t not_empty;
} fq_t;
void fq_init(fq_t *q)
{
    q->in = q->out = q->used = 0;
    pthread_mutex_init(&q->lock, NULL);
    pthread_cond_init(&q->not_full, NULL);
    pthread_cond_init(&q->not_empty, NULL);
}
void fq_put(fq_t *q, const frame_t *f, int n)
{
    int i;
    pthread_mutex_lock(&q->lock);
    /* loop because of Mesa semantics / spurious wakeups */
    while (q->used + n > CAP)
        pthread_cond_wait(&q->not_full, &q->lock);
    for (i = 0; i < n; i++) {
        q->slot[q->in] = f[i];
        q->in = (q->in + 1) % CAP;
    }
    q->used += n;
    /* n frames arrived so up to n getters can run: broadcast */
    pthread_cond_broadcast(&q->not_empty);
    pthread_mutex_unlock(&q->lock);
}
int fq_get(fq_t *q, frame_t *dst, int timeout_ms)
{
    struct timespec dl;
    int rc = 0;
    clock_gettime(CLOCK_REALTIME, &dl);
    dl.tv_sec += timeout_ms / 1000;
    dl.tv_nsec += (long)(timeout_ms % 1000) * 1000000L;
    if (dl.tv_nsec >= 1000000000L) {
        dl.tv_nsec -= 1000000000L;
        dl.tv_sec += 1;
    }
    pthread_mutex_lock(&q->lock);
    while (q->used == 0 && rc == 0)
        rc = pthread_cond_timedwait(&q->not_empty, &q->lock, &dl);
    if (q->used == 0) {
        pthread_mutex_unlock(&q->lock);
        return -1;
    }
    *dst = q->slot[q->out];
    q->out = (q->out + 1) % CAP;
    q->used--;
    /* exactly one slot was freed so one signal is enough */
    pthread_cond_signal(&q->not_full);
    pthread_mutex_unlock(&q->lock);
    return 0;
}

--- page 7 of 32 ---
CS 4470 Final, response export 2026-12-10
Page 7
Question 3
(a) U = 0.1667 + 0.25 + 0.2333 + 0.2333 = 0.8833. U <= 1 is necessary for EDF. It is sufficient only
when D = T, which is not the case here, so the demand has to be checked.
(b) La = [ (6-5)/6 + (12-8)/4 + (30-14)*7/30 + (30-23)*7/30 ] / (1 - 0.8833)
       = (0.1667 + 1 + 3.7333 + 1.6333) / 0.11667 = 56
    Check all deadlines in (0, 56].
(c)
  h(5) = 1      h(8) = 4      h(11) = 5
  h(14) = 12    h(17) = 13    h(20) = 16
  h(23) = 24    h(29) = 25    h(32) = 28
  h(35) = 29    h(41) = 30    h(44) = 40
  h(47) = 41    h(53) = 49    h(56) = 52
(d) Not schedulable. At t = 23, h = 24 > 23. It is the only violation in the interval.
Question 4
(i) FALSE. Lehoczky's set: C = (26, 62), T = (70, 100). Responses of the successive jobs of task 2 are
114, 102, 116, 104, 118, 106, 94. The worst is the fifth job (118), not the first (114).
(ii) FALSE. Two tasks H and L, two locks A and B, taken in opposite orders.
  1. H runs and locks B.
  2. L runs and locks A.
  3. L asks for B and blocks. H asks for A and blocks.
  Circular wait, and inheritance does nothing to break it. (H has the higher priority and neither task
  ever suspends itself except on a lock.)
(iii) FALSE.
  A: rel 0, C 3, due 6, middle priority
  H: rel 2, C 1, due 5, top priority
  B: rel 0, C 6, due 15, lowest
  With full times: A 0-3, H 3-4, B 4-10. OK.
  If A needs only 1: A 0-1, then B starts (H is not here yet) 1-7, H 7-8. H was due at 5.
(iv) TRUE.
  Only if: when U > 1 demand over the hyperperiod is more than the hyperperiod, so some deadline is
  missed under any algorithm.
  If: at t = Ti the demand from tasks 1..i is sum of (Ti/Tj)Cj, with no ceilings because the periods
  divide. This is Ti * sum(Cj/Tj) <= Ti * U <= Ti. Hence Ri <= Ti for every i.
Question 5
(a) Frame must be >= 5 and divide H = 60, so 5, 6, 10, 12, 15, 20, 30, 60.
    Test 2f - gcd(Ti, f) <= Di
      f = 5    5, 5, 5, 5       pass
      f = 6    fails on τ1
      f = 10   10, 15, 10, 10   pass
      f = 12   22 for τ1        fail, larger ones fail too
    Frame sizes 5 and 10.
(b) Using f = 10.
   0-10 | T1=2 + T2=3 + T3=5   -> 10
  10-20 | T1=2 + T4a=8   -> 10
  20-30 | T1=2 + T2=3 + T4b=1   -> 6
  30-40 | T1=2 + T2=3 + T3=5   -> 10
  40-50 | T1=2   -> 2
  50-60 | T1=2 + T2=3   -> 5
    The long task is cut into 2 slices, 8 + 1 = 9.

--- page 8 of 32 ---
CS 4470 Final, response export 2026-12-10
Page 8
Candidate 21056
Submitted 11:59, December 10, 2026
Question 1
(a) R1 -> priority 1. R2 -> priority 3.
(b) Each lower priority critical section with a high enough ceiling can get in the way once so I add
them up.
B1 = 3 + 5 = 8
B2 = 3 + 5 = 8 (push-through, τ2 does not use R1 but it still gets delayed)
B3 = 5 + 7 = 12
B4 = 0
(c)
R1 = 9 + 8 = 17
R2 = 14+8 = 22, 31, 40, 40. R2 = 40
R3 = 11+12 = 23, 46, 69, 78, 101, 110, 124, 133, 133. R3 = 133
R4 = 19, 53, 85, 108, 117, 131, 151, 174, 183, 197, 206, 206. R4 = 206
(d) Not all. R2 = 40 > 36 and R3 = 133 > 120.
For x: B2 = 3 + x. R2 = 14 + 3 + x + 18 has to be <= 36 so x <= 1. With x = 1, B3 = 8 and R3 comes to
106, fine. So x = 1.

--- page 9 of 32 ---
CS 4470 Final, response export 2026-12-10
Page 9
Question 2
typedef struct {
    frame_t         ring[CAP];
    int             rd;          /* next slot to read  */
    int             wr;          /* next slot to write */
    int             fill;        /* items in the ring  */
    pthread_mutex_t mtx;
    pthread_cond_t  cv_space;    /* signalled when a slot frees */
    pthread_cond_t  cv_item;     /* signalled when an item arrives */
} fq_t;
void fq_init(fq_t *q)
{
    q->rd = q->wr = q->fill = 0;
    pthread_mutex_init(&q->mtx, NULL);
    pthread_cond_init(&q->cv_space, NULL);
    pthread_cond_init(&q->cv_item, NULL);
}
void fq_put(fq_t *q, const frame_t *f, int n)
{
    pthread_mutex_lock(&q->mtx);
    while (q->fill + n > CAP)                 /* re-check on every wakeup */
        pthread_cond_wait(&q->cv_space, &q->mtx);
    for (int k = 0; k < n; k++) {
        q->ring[q->wr] = f[k];
        q->wr = (q->wr + 1) % CAP;
        q->fill++;
    }
    pthread_cond_signal(&q->cv_item);
    pthread_mutex_unlock(&q->mtx);
}
int fq_get(fq_t *q, frame_t *out, int timeout_ms)
{
    int err = 0;
    struct timespec until;
    clock_gettime(CLOCK_REALTIME, &until);
    long ns = until.tv_nsec + timeout_ms * 1000000LL % 1000000000LL;
    until.tv_sec += timeout_ms / 1000 + ns / 1000000000L;
    until.tv_nsec = ns % 1000000000L;
    pthread_mutex_lock(&q->mtx);
    while (q->fill == 0 && !err)              /* re-check on every wakeup */
        err = pthread_cond_timedwait(&q->cv_item, &q->mtx, &until);
    if (q->fill == 0) {
        pthread_mutex_unlock(&q->mtx);
        return -1;
    }
    *out = q->ring[q->rd];
    q->rd = (q->rd + 1) % CAP;
    q->fill--;
    pthread_cond_signal(&q->cv_space);
    pthread_mutex_unlock(&q->mtx);
    return 0;
}

--- page 10 of 32 ---
CS 4470 Final, response export 2026-12-10
Page 10
Question 3
(a) U = 1/6 + 1/4 + 7/30 + 7/30 = 0.883. Less than 1.
(b) The largest relative deadline is 23, so after t = 23 every task has had a deadline and the pattern
just carries on. Check up to 23.
(c)
  t = 5: demand 1
  t = 8: demand 4
  t = 11: demand 5
  t = 14: demand 12
  t = 17: demand 13
  t = 20: demand 16
  t = 23: demand 24
(d) Fails at t = 23. Demand 24 is more than 23. Not schedulable.
Question 4
(i) False. Example τ1 (C=3, T=7), τ2 (C=6, T=11), U = 0.97. First job of τ2: 6 + 2*3 = 12. Second job
finishes at 24, released at 11, so its response is 13. 13 > 12.
(ii) True. With priority inheritance the task holding the lock always gets raised so it can finish its
critical section and let go. Nobody can wait forever, the blocking time is bounded.
(iii) True. If a job finishes early everything behind it just moves forward, so it can only help.
(iv) True. Say the shorter periods all divide T_i. Then in one T_i there are exactly T_i/T_j jobs of
each τj, no partial ones. Total work up to T_i = T_i * (U1 + ... + Ui) which is <= T_i when U <= 1. So
it's done in time, and that is the worst case because everything was released together.
Question 5
(a) Hyperperiod 60.
f >= max C of the tasks I'm not splitting = 5
f divides 60
2f - gcd(f,T) <= D. Tried 5 -> 10-5 = 5 ok for all. 10 -> 20-10 = 10 ok, 20-5 = 15 ok, ok, ok. 12 -> 22
no.
So f = 5 or f = 10.
(b) f = 10
  t=0   τ1:2  τ2:3  τ4:4
  t=10  τ1:2  τ2:3  τ3:5
  t=20  τ1:2  τ4:5
  t=30  τ1:2  τ2:3
  t=40  τ1:2  τ3:5
  t=50  τ1:2  τ2:3
τ4 = 4 + 5 = 9

--- page 11 of 32 ---
CS 4470 Final, response export 2026-12-10
Page 11
Candidate 21397
Submitted 12:54, December 10, 2026
Question 1
a) R1 ceiling = priority of τ1. R2 ceiling = priority of τ3.
b) B1 = 5 (τ4 in R1). B2 = 5, same section: τ4 can be promoted over τ2 while τ1 waits. B3 = 7 (τ4 in
R2). B4 = 0.
c) R1 = 14.
R2 = 14+5+9 = 28, then 14+5+18 = 37, stays 37.
R3 = 18, 41, 64, 73, 96, stays 96.
R4 = 19, 53, 85, 108, 117, 131, 151, 174, 183, 197, stays 197.
d) τ2 misses (37 against 36). To get R2 <= 36 I need B2 <= 4, and τ3's own R1 section is only 3, so x =
4 works and is the largest.
Question 2
/* one condition variable, everybody is woken every time and re-checks */
typedef struct { frame_t b[CAP]; int h; int c;
                 pthread_mutex_t mu; pthread_cond_t changed; } fq_t;
void fq_init(fq_t *q) {
  q->h = 0; q->c = 0;
  pthread_mutex_init(&q->mu, 0); pthread_cond_init(&q->changed, 0);
}
void fq_put(fq_t *q, const frame_t *f, int n) {
  pthread_mutex_lock(&q->mu);
  while (q->c > CAP - n) pthread_cond_wait(&q->changed, &q->mu);
  for (int i = 0; i < n; ++i) { q->b[(q->h + q->c) % CAP] = f[i]; q->c++; }
  pthread_cond_broadcast(&q->changed);
  pthread_mutex_unlock(&q->mu);
}
int fq_get(fq_t *q, frame_t *out, int timeout_ms) {
  struct timespec end; int got = -1;
  clock_gettime(CLOCK_REALTIME, &end);
  long long ns = end.tv_nsec + 1000000LL * timeout_ms;
  end.tv_sec += ns / 1000000000LL; end.tv_nsec = ns % 1000000000LL;
  pthread_mutex_lock(&q->mu);
  for (;;) {
    if (q->c > 0) {
      *out = q->b[q->h]; q->h = (q->h + 1) % CAP; q->c--;
      pthread_cond_broadcast(&q->changed);
      got = 0; break;
    }
    if (got == -2) { got = -1; break; }       /* timed out AND still empty */
    if (pthread_cond_timedwait(&q->changed, &q->mu, &end) == ETIMEDOUT) got = -2;
  }
  pthread_mutex_unlock(&q->mu);
  return got;
}

--- page 12 of 32 ---
CS 4470 Final, response export 2026-12-10
Page 12
Question 3
a) 1/6 + 3/12 + 7/30 + 7/30 = 53/60. Below 1, which EDF must have, but deadlines are shorter than
periods so this alone proves nothing.
b) sum (Ti - Di)Ui = 1/6 + 1 + 7/5 + 49/30 = 4.2
   4.2 / (7/60) = 36
   Largest D is 24, so check up to 36.
c)
  h(5) = 1      h(8) = 4
  h(11) = 5     h(17) = 6
  h(20) = 9     h(23) = 17
  h(24) = 24    h(29) = 25
  h(32) = 28    h(35) = 29
d) Schedulable. h(t) <= t at every deadline up to the limit. t = 24 is exactly full (24 = 24) and that
is allowed.
Question 4
i) False. C = 26, 62 and T = 70, 100. Released together, the first job of the second task takes 114 and
its fifth takes 118.
ii) False. L locks A. H arrives, preempts, locks B, then requests A: blocked, L inherits. L now requests
B. Held by H. Deadlock.
iii) False. A (rel 0, C 4, due 10), H (rel 3, C 2, due 5), L (rel 0, C 5, due 12). H top, L bottom.
   Worst case: A 0-4, H 4-6, L 6-11.
   A short (2): A 0-2, L 2-7, H 7-9, which is late.
iv) True. U > 1 can't be scheduled by anything. If U <= 1, look at the interval [0, Ti] after a
simultaneous release. Every Tj above divides Ti so the demand is Ti(C1/T1 + ... + Ci/Ti) <= Ti. All of
it fits before Ti, so τi's worst response is <= Ti.
Question 5
a) f | 60, f >= 5, 2f - gcd <= D.
   5 yes (5,5,5,5). 6 yes (10,9,6,6). 10 yes (10,15,10,10). 12 no (22 > 10). 15 no (25 > 10). Bigger no.
   5, 6, 10
b) f = 5
  t=0   τ1:2  τ2:3
  t=5   τ4:3
  t=10  τ1:2  τ4:2
  t=15  τ2:3
  t=20  τ1:2  τ4:2
  t=25  τ3:5
  t=30  τ1:2  τ2:3
  t=35  τ4:2
  t=40  τ1:2
  t=45  τ2:3
  t=50  τ1:2
  t=55  τ3:5
   τ4: 3+2+2+2 = 9

--- page 13 of 32 ---
CS 4470 Final, response export 2026-12-10
Page 13
Candidate 21562
Submitted 11:44, December 10, 2026
Question 1
(a) Ceiling of R1 = P1, ceiling of R2 = P3.
(b) B1 = 5. B2 = 0 (uses no resource). B3 = 7. B4 = 0.
(c) R1 = 9+5 = 14
    R2 = 14+9 = 23
    R3 = 18, 41, 64, 73, 96, 96 -> 96
    R4 = 19, 53, 85, 108, 117, 131, 151, 174, 183, 197, 206 -> 206
(d) Yes, every R is inside its period. The section only matters to τ1, which needs 9 + x <= 24, so x can
go up to 15.
Question 2
typedef struct {
    frame_t q[CAP];
    int head, tail, n;
    pthread_mutex_t mx;
    pthread_cond_t full_cv, empty_cv;
} fq_t;
void fq_init(fq_t *s) {
    s->head = 0; s->tail = 0; s->n = 0;
    pthread_mutex_init(&s->mx, NULL);
    pthread_cond_init(&s->full_cv, NULL);
    pthread_cond_init(&s->empty_cv, NULL);
}
void fq_put(fq_t *s, const frame_t *f, int n) {
    pthread_mutex_lock(&s->mx);
    if (CAP - s->n < n)                      // not enough room, sleep
        pthread_cond_wait(&s->full_cv, &s->mx);
    for (int i = 0; i < n; i++) {
        s->q[s->tail] = f[i];
        s->tail = (s->tail + 1) % CAP;
    }
    s->n = s->n + n;
    pthread_cond_broadcast(&s->empty_cv);
    pthread_mutex_unlock(&s->mx);
}
int fq_get(fq_t *s, frame_t *out, int timeout_ms) {
    struct timespec ts;
    clock_gettime(CLOCK_REALTIME, &ts);
    ts.tv_sec += timeout_ms / 1000;
    ts.tv_nsec += (timeout_ms % 1000) * 1000000;
    pthread_mutex_lock(&s->mx);
    while (s->n == 0) {
        if (pthread_cond_timedwait(&s->empty_cv, &s->mx, &ts) != 0)
            break;
    }
    if (s->n == 0) {
        pthread_mutex_unlock(&s->mx);
        return -1;
    }
    *out = s->q[s->head];
    s->head = (s->head + 1) % CAP;
    s->n = s->n - 1;
    pthread_cond_broadcast(&s->full_cv);
    pthread_mutex_unlock(&s->mx);
    return 0;
}

--- page 14 of 32 ---
CS 4470 Final, response export 2026-12-10
Page 14
Question 3
(a) U = 53/60 = 0.883 < 1. Passing this is necessary but, since some D < T, not sufficient.

… (the rest is in the original file)
```

## CS4470\_Lab7\_Handout.pdf

[Open the file](inputs/CS4470_Lab7_Handout.pdf) · PDF, 83 KB

```
--- page 1 of 2 ---
CS 4470 Lab 7, Fall 2026
Page 1
CS 4470 Lab 7: Bounded queue with condition variables
Fall 2026  |  Week 11  |  Printed copy permitted in the final examination
In this lab you build and test a bounded queue that passes one item at a time between threads.
Start from the code below. It compiles and works for single items.
typedef struct {
    item_t          ring[QSIZE];
    int             rd;          /* next slot to read  */
    int             wr;          /* next slot to write */
    int             fill;        /* items in the ring  */
    pthread_mutex_t mtx;
    pthread_cond_t  cv_space;    /* signalled when a slot frees */
    pthread_cond_t  cv_item;     /* signalled when an item arrives */
} bq_t;
void bq_init(bq_t *q)
{
    q->rd = q->wr = q->fill = 0;
    pthread_mutex_init(&q->mtx, NULL);
    pthread_cond_init(&q->cv_space, NULL);
    pthread_cond_init(&q->cv_item, NULL);
}
void bq_put(bq_t *q, item_t it)
{
    pthread_mutex_lock(&q->mtx);
    while (q->fill == QSIZE)                  /* re-check on every wakeup */
        pthread_cond_wait(&q->cv_space, &q->mtx);
    q->ring[q->wr] = it;
    q->wr = (q->wr + 1) % QSIZE;
    q->fill++;
    pthread_cond_signal(&q->cv_item);
    pthread_mutex_unlock(&q->mtx);
}
item_t bq_get(bq_t *q)
{
    item_t it;
    pthread_mutex_lock(&q->mtx);
    while (q->fill == 0)                      /* re-check on every wakeup */
        pthread_cond_wait(&q->cv_item, &q->mtx);
    it = q->ring[q->rd];
    q->rd = (q->rd + 1) % QSIZE;
    q->fill--;
    pthread_cond_signal(&q->cv_space);
    pthread_mutex_unlock(&q->mtx);
    return it;
}
Tasks
1. Run the queue with one producer and one consumer, then with four of each. Record throughput
for QSIZE = 1, 8 and 64.
2. Replace each while with if and run the test again. Explain what you see.
3. Move each signal call after the unlock. Does the queue still work? Measure the difference.
4. Reimplement the queue with two counting semaphores and a mutex. Explain why the order of
the two waits matters.

--- page 2 of 2 ---
CS 4470 Lab 7, Fall 2026
Page 2
What to hand in
Your code, the throughput table, and no more than one page of explanation. Due at the start of the
week 12 lab.
```

## Exam\_Room\_Log\_2026-12-10.docx

[Open the file](inputs/Exam_Room_Log_2026-12-10.docx) · Word document, 37 KB

#### Examination room log

Examination: CS 4470 final Date: Thursday, December 10, 2026  
Compiled from the invigilators' sheets by Isabella Holmes, Examinations Office

##### Room 214

Invigilator: Amanda Reid. 9:00 to 12:00. Front bench seats 1 to 4, rear bench seats 5 to 8, numbered left to right.

| **Seat** | **Candidate** | **Submitted** |
|----------|---------------|---------------|
| 1        | 20418         | 11:38         |
| 2        | 22695         | 11:22         |
| 3        | 21056         | 11:59         |
| 4        | 22081         | 10:31         |
| 5        | 23951         | 11:46         |
| 6        | 21562         | 11:44         |
| 7        | 23014         | 11:49         |
| 8        | (empty)       |               |

| **Time** | **Entry**                                                                                                                   |
|----------|-----------------------------------------------------------------------------------------------------------------------------|
| 8:52     | Workstations checked. Clock on rear wall is 2 minutes slow, time taken from the exam client.                                |
| 9:00     | Started. All seven present.                                                                                                 |
| 9:20     | Seat 3 has a printed handout. Checked: Lab 7, permitted. Seats 1 and 5 have the same.                                       |
| 9:48     | Seat 2 asked whether pseudocode is acceptable in Question 2. Told to follow the paper.                                      |
| 10:31    | Seat 4 submitted and left.                                                                                                  |
| 10:40    | Dr. Mensah telephoned with a correction. Read aloud twice and written on the board: "Question 3, task τ3: D is 14, not 24." |
| 11:05    | Seat 1 to restroom, back 11:09.                                                                                             |
| 11:59    | Last submission (seat 3).                                                                                                   |

##### Room 118

Invigilator: Juan Thompson. 9:00 to 12:00. Single desks.

| **Seat** | **Candidate** | **Submitted** |
|----------|---------------|---------------|
| 1        | 23608         | 11:55         |
| 2        | (empty)       |               |
| 3        | 22340         | 11:51         |
| 4        | (empty)       |               |
| 5        | 20733         | 11:57         |

| **Time** | **Entry**                                                                                                                                       |
|----------|-------------------------------------------------------------------------------------------------------------------------------------------------|
| 9:00     | Started. Three present.                                                                                                                         |
| 9:06     | Seat 1 has the Lab 7 handout, permitted.                                                                                                        |
| 10:15    | Exam client froze at seat 5. Restarted, no text lost, about 2 minutes.                                                                          |
| 10:52    | Dr. Mensah telephoned. Correction read out and written on the board: "Question 3, task τ3: D is 14, not 24." All three candidates acknowledged. |
| 11:57    | Last submission (seat 5).                                                                                                                       |

##### Testing Center, room T-03

Invigilator: Emily Fernandez. 8:30 to 1:00 p.m., time and a half.

| **Seat** | **Candidate** | **Submitted** |
|----------|---------------|---------------|
| A        | 23377         | 12:41         |
| C        | 21397         | 12:54         |

| **Time** | **Entry**                                                                                             |
|----------|-------------------------------------------------------------------------------------------------------|
| 8:30     | Started. Both present.                                                                                |
| 10:30    | Scheduled break, 10 minutes, both candidates. Clock not stopped.                                      |
| 11:20    | Seat A asked for noise-reducing headphones. Supplied.                                                 |
| 12:54    | Last submission (seat C).                                                                             |
| 1:00     | Closed. No calls or messages were received from the instructor or the other rooms during the session. |

## Mensah\_handover\_2026-12-10.eml

[Open the file](inputs/Mensah_handover_2026-12-10.eml) · email, 1 KB

```
From: Richard Mensah <r.mensah@tamiamiaero.edu>
To: Kimberly Boudreaux <k.boudreaux@tamiamiaero.edu>
Cc: Crystal Walsh <c.walsh@tamiamiaero.edu>
Date: Thu, 10 Dec 2026 18:05:22 -0500
Subject: CS 4470 final - handover

Kimberly,

My leave starts tomorrow, so here is where the CS 4470 final stands.

- The exam client export has all 12 responses. Nobody was absent.
- The marking key is the one I wrote on Tuesday. The Question 3 table in
  the printed paper had a typo. I phoned it through during the exam and the
  key uses the corrected figure.
- I ran the Question 2 code through the autograder this afternoon. The log
  is as it came out. I have not looked into any of the results.
- Crystal has agreed to first-mark Question 1 tomorrow from the key. She has
  not seen Questions 2 to 5, so those need marking from scratch.
- Lab 7 was the only printed material allowed. Several of them will have
  built Question 2 on it, which is what I told them to do.

I will not be reading email after tonight.

Richard
```

## Q2\_autograder\_log.txt

[Open the file](inputs/Q2_autograder_log.txt) · text, 2 KB

```
fqcheck 2.3   CS4470 final Q2   run 2026-12-10 15:12:40 -0500   host cca-lab-grader1
build: gcc -std=gnu11 -O2 -Wall wrapper.c -lpthread     CAP=8     watchdog 30 s per test
wrapper.c includes: stdio stdlib stdint string time pthread semaphore unistd

T1 build
T2 single thread, batches of 5, order check with wrap-around
T3 1 producer, 1 consumer, batches of 1, 20000 frames
T4 4 producers, 4 consumers, batches of 1, 40000 frames
T5 1 producer, 1 consumer, batches of up to 3, 18000 frames
T6 fq_get on an empty queue, 50 ms limit, 20 repeats, must return -1 after 50 to 60 ms
T7 4 producers, 4 consumers, batches of up to 2, 80000 frames

candidate   T1      T2      T3      T4      T5      T6      T7      passed
20418       FAIL    -       -       -       -       -       -       0/7
20733       pass    pass    pass    pass    pass    20/20   pass    7/7
21056       pass    pass    pass    pass    pass    20/20   pass    7/7
21397       FAIL    -       -       -       -       -       -       0/7
21562       pass    pass    pass    FAIL    FAIL    19/20   FAIL    3/7
22081       pass    pass    pass    pass    pass    20/20   pass    7/7
22340       pass    pass    pass    pass    pass    20/20   pass    7/7
22695       pass    pass    pass    pass    pass    20/20   pass    7/7
23014       pass    pass    pass    pass    pass    20/20   pass    7/7
23377       FAIL    -       -       -       -       -       -       0/7
23608       pass    pass    pass    pass    pass    20/20   pass    7/7
23951       pass    pass    pass    pass    pass    20/20   pass    7/7

--- build errors ---
20418.c:35:35: error: ‘ETIMEDOUT’ undeclared (first use in this function)
21397.c:31:62: error: ‘ETIMEDOUT’ undeclared (first use in this function)
23377.c:38:19: error: ‘ETIMEDOUT’ undeclared (first use in this function)

--- test failures ---
21562  T4  duplicate or missing frames
21562  T5  duplicate or missing frames
21562  T6  repeat 14 returned -1 after 0.1 ms
21562  T7  duplicate or missing frames

end of log
```
