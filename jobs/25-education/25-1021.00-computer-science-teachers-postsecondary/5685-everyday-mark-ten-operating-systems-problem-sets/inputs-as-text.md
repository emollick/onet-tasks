# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AS-07\_Marking\_and\_Feedback\_Standard.pdf

[Open the file](inputs/AS-07_Marking_and_Feedback_Standard.pdf) · PDF, 31 KB

```
AS-07 Marking and Feedback Standard, rev. 4
Page 1
Oakwood Apprentice College
Marking and Feedback Standard
Document
AS-07, revision 4
In force from
August 18, 2025
Owner
Abigail Simpson, Academic Dean
Applies to
All graded coursework in credit-bearing courses
1. Marking
1.1  Work is marked by candidate number. Do not try to identify the student.
1.2  Mark to the marking scheme for the assignment. The smallest unit is half a point. No part goes below
zero or above its maximum.
1.3  Follow-through. An error costs points once, where it is made. Later work that is correct given the earlier
error earns full points, even if its result differs from the true answer.
1.4  A correct answer by another valid route, or in other notation, earns full points. If the scheme does not
foresee an answer, award what its nearest provision would give and record that in the reason.
1.5  A part left blank earns zero. Spelling and grammar are not marked unless the scheme says so.
1.6  Every point withheld is entered on the Deductions tab of the mark sheet: candidate, part, points lost,
and the reason in one sentence that names the error. Deductions on that tab must agree with the
Marks tab.
2. Late work
2.1  There is a grace period of 15 minutes after the deadline. Work received in that time is on time, whatever
the system flag says.
2.2  After that, the penalty is 10% of the points available for the assignment for each day or part of a day,
counted from the deadline. Work more than five days late earns zero.
2.3  If the instructor has agreed an extension, the extended deadline replaces the original one.
2.4  The penalty is taken from the total, not from individual parts, and is shown separately. The points
earned before the penalty stay visible to the student.
2.5  Where there is more than one attempt, the last one received by the deadline is marked.
3. Feedback to students
3.1  Each student receives one page. It carries the candidate number, the points for each problem and part,
the total, any late penalty, and the final mark.
3.2  For every part that lost points, say what was wrong in this student's work and what the correct
reasoning or result is. A student should be able to fix the mistake from the feedback alone.
3.3  Where follow-through points were given, tell the student what the true answer was.
3.4  Name one thing the student did well, pointing at the place in their work. Name one thing to practise
before the next assignment.
3.5  Write to the student as "you". Do not mention other candidates, rank the student, or speculate about
effort.
3.6  If the total before any late penalty is below 60%, invite the student to the Learning Center: Mondays and
Wednesdays, 4:30 to 6:00 p.m., Room 112.
```

## PS2\_handout.pdf

[Open the file](inputs/PS2_handout.pdf) · PDF, 83 KB

```
--- page 1 of 2 ---
CSC 240 Operating Systems, Spring 2026. Problem Set 2
Page 1
Oakwood Apprentice College
CSC 240 Operating Systems: Problem Set 2
Spring 2026. Instructor: Caleb Dominguez. Set Thursday, January 29. Due Thursday, February 12,
11:59 p.m., as one PDF on the course site. 50 points.
Put your candidate number in the file name and your name nowhere. Show working: most of the points
are for how you got there. You may talk problems over with classmates, but what you submit has to be
written by you alone.
Problem 1. CPU scheduling (16 points)
Five processes arrive at a single CPU. All times are in milliseconds.
Process
Arrival time
CPU burst
P1
0
8
P2
3
2
P3
4
1
P4
5
8
P5
8
5
Use these conventions. Context switches take no time. If there is a tie, the process already running
keeps the CPU; if neither is running, the one that arrived first goes first. In round robin, a process that
arrives at the same instant a quantum ends joins the ready queue ahead of the process whose quantum
has just ended.
(a) Draw the Gantt chart for shortest remaining time first (preemptive SJF). [4]
(b) Draw the Gantt chart for round robin with a quantum of 3 ms. [4]
(c) For each schedule, tabulate the completion, turnaround and waiting time of every process, and give
the average turnaround and average waiting time. [5]
(d) The CPU belongs to a server that runs interactive terminal sessions. Which of the two algorithms
would you choose? Support your choice with at least one figure from your own charts or table.
Then say what happens to round robin if the quantum is cut to 1 ms, and if it is made very large.
[3]
Problem 2. A race (10 points)
Two threads share an integer x, which is 5 at the start. Each thread runs once. Each statement compiles
to three instructions: load x into a register, compute in the register, store the register to x.
T1:  x = x + 3;          T2:  x = x * 2;
(a) List every value x can have when both threads have finished. [4]
(b) Give one interleaving, instruction by instruction, that leaves x equal to 8. [3]
(c) Add a mutex so that neither update can be lost. Show the code for both threads. Which final values
are still possible, and why? [3]

--- page 2 of 2 ---
CSC 240 Operating Systems, Spring 2026. Problem Set 2
Page 2
Problem 3. A print queue (12 points)
A label-printing service keeps its jobs in a ring buffer with 8 slots. Two producer threads add jobs and
three consumer threads take them out and print them.
#define N 8
job buffer[N];
int in = 0;     /* next slot to fill  */
int out = 0;    /* next slot to empty */
(a) Name the semaphores you need. Give the initial value of each one and say what it counts or
protects. [3]
(b) Write producer() and consumer() in C or clear pseudocode, using semaphores only, with
wait() and signal(). No busy waiting. [6]
(c) A colleague swaps the two wait() calls at the top of the producer, so that it takes the mutex first.
The consumer is not changed. Say exactly what goes wrong and when. [3]
Problem 4. Banker's algorithm (12 points)
A system has five processes and three resource types, A, B and C. At the moment Available = (3, 2, 3).
Allocation
Max
A
B
C
A
B
C
P0
2
0
3
7
5
4
P1
0
1
1
3
1
1
P2
2
1
1
6
1
2
P3
2
1
2
3
2
5
P4
1
2
3
4
7
6
(a) Compute the Need matrix. [3]
(b) Show that the state is safe. Give a safe sequence and the Work vector after each process finishes.
[4]
(c) P4 now requests (0, 1, 2). Should the request be granted at once? Show each step of the algorithm.
[3]
(d) Explain the difference between an unsafe state and a deadlocked state. [2]
```

## PS2\_mark\_sheet\_template.xlsx

[Open the file](inputs/PS2_mark_sheet_template.xlsx) · Excel workbook, 7 KB

**Sheet: Marks**

| Oakwood Apprentice College: mark sheet |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Course | CSC 240 Operating Systems |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Assignment | Problem Set 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Term | Spring 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Marked by |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date marked |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Candidate | 1a | 1b | 1c | 1d | 2a | 2b | 2c | 3a | 3b | 3c | 4a | 4b | 4c | 4d | Total before penalty |
| Max | 4 | 4 | 5 | 3 | 4 | 3 | 3 | 3 | 6 | 3 | 3 | 4 | 3 | 2 | 50 |

… (more columns in the original file)

**Sheet: Deductions**

| Candidate | Part | Points lost | Reason |
|---|---|---|---|

## PS2\_marking\_scheme.docx

[Open the file](inputs/PS2_marking_scheme.docx) · Word document, 38 KB

#### CSC 240 Problem Set 2: marking scheme

C. Dominguez, 2/9/2026. 50 points. Half points allowed. Follow-through as in AS-07, so check later parts against the student's own earlier figures and not only against the true ones.

##### Problem 1. Scheduling (16)

| Part | Pts | How the points are given                                                                                                                                                                                                                                                                       |
|------|-----|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1a   | 4   | Every slice right: 4. Take off 1 for each wrong scheduling decision; the slices that shift because of it are not penalised again. Non-preemptive SJF drawn instead: 1 in all.                                                                                                                  |
| 1b   | 4   | Same as 1a. A queueing mistake that repeats in the same chart counts once. Wrong quantum but round robin otherwise done properly: 2 in all.                                                                                                                                                    |
| 1c   | 5   | Turnaround: 1 per schedule. Waiting: 1 per schedule. Averages: 0.5 per schedule, for both averages right on the student's own columns. Arithmetic slip in a column: 0.5 off that column. Column computed from a wrong definition: 0 for that column, in both schedules.                        |
| 1d   | 3   | 1: a choice argued from response time or from starvation. Average turnaround or waiting time on its own does not earn this. 1: a figure from the student's own charts or table that supports that argument. 1: the quantum, 0.5 for what happens when it is very small and 0.5 for very large. |

##### Problem 2. Race (10)

| Part | Pts | How the points are given                                                                                                                                                                                            |
|------|-----|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 2a   | 4   | 1 for each correct value. Take off 1 for each value listed that cannot occur.                                                                                                                                       |
| 2b   | 3   | 3: every load and store in order, ending at 8. Register contents need not be written out. 2: a valid trace with a lost update that ends at some other value. 1: lost update described in words only, with no trace. |
| 2c   | 3   | 1: one lock, the same in both threads, held from the load to the store. 1: the complete list of values still possible. 1: the reason, which is about what a lock does and does not control.                         |

##### Problem 3. Print queue (12)

| Part | Pts | How the points are given                                                                                                                                                                                                                                                                                                     |
|------|-----|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 3a   | 3   | 1 for each of the three initial values. Any names will do. Initial values are marked here only, not again in 3b.                                                                                                                                                                                                             |
| 3b   | 6   | 3 for the producer and 3 for the consumer. In each: 1 for waiting on the right counting semaphore before taking the mutex; 1 for the buffer access and the index update both inside the mutex; 1 for signalling the right counting semaphore afterwards. Helper functions are fine. Either order of the two signals is fine. |
| 3c   | 3   | 1: it is a deadlock. 1: the producer sleeps on the full buffer while it holds the mutex. 1: why no consumer can wake it.                                                                                                                                                                                                     |

##### Problem 4. Banker's algorithm (12)

| Part | Pts | How the points are given                                                                                                                                                                                                                                                                                                  |
|------|-----|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 4a   | 3   | 0.5 off for each wrong entry.                                                                                                                                                                                                                                                                                             |
| 4b   | 4   | 2: a sequence that is safe given the student's Need matrix. There is more than one, so test the one in front of you. 2: Work after each step, for the order the student gave. 0.5 off for each slip, not repeated when it carries down. Wrong quantity added all the way down: 0 of these 2. No Work shown: 0 of these 2. |
| 4c   | 3   | 1: request checked against Need and against Available. 1: the provisional state, 0.5 for Available and 0.5 for P4's row (Allocation and Need). 1: safety algorithm run again on the whole provisional state, and the decision that follows from it.                                                                       |
| 4d   | 2   | 1: what deadlock is. 1: what unsafe means, including that deadlock need not follow.                                                                                                                                                                                                                                       |

## PS2\_submission\_log.csv

[Open the file](inputs/PS2_submission_log.csv) · CSV table, 1 KB

| candidate | attempt | due\_at\_et | received\_at\_et | system\_flag | pages | in\_batch\_pdf |
|---|---|---|---|---|---|---|
| 4102 | 1 | 2026-02-12 23:59 | 2026-02-11 21:14:07 | ON TIME | 3 | Y |
| 4105 | 1 | 2026-02-12 23:59 | 2026-02-12 19:40:52 | ON TIME | 3 | Y |
| 4109 | 1 | 2026-02-12 23:59 | 2026-02-12 22:31:18 | ON TIME | 2 | Y |
| 4113 | 1 | 2026-02-12 23:59 | 2026-02-12 17:05:33 | ON TIME | 2 | Y |
| 4118 | 1 | 2026-02-12 23:59 | 2026-02-12 23:52:46 | ON TIME | 2 | Y |
| 4121 | 1 | 2026-02-12 23:59 | 2026-02-12 18:22:10 | ON TIME | 3 | N |
| 4121 | 2 | 2026-02-12 23:59 | 2026-02-12 20:47:29 | ON TIME | 3 | Y |
| 4127 | 1 | 2026-02-12 23:59 | 2026-02-15 22:48:03 | LATE | 3 | Y |
| 4130 | 1 | 2026-02-12 23:59 | 2026-02-13 01:57:41 | LATE | 2 | Y |
| 4134 | 1 | 2026-02-12 23:59 | 2026-02-13 00:08:25 | LATE | 3 | Y |
| 4139 | 1 | 2026-02-12 23:59 | 2026-02-14 16:20:14 | LATE | 3 | Y |

## PS2\_submissions\_batch.pdf

[Open the file](inputs/PS2_submissions_batch.pdf) · PDF, 532 KB

```
--- page 1 of 26 ---
Problem 1
(a) SRTF
P1
P2
P3
P1
P5
P4
0
3
5
6
11
16
24
(b) Round robin, q = 3
P1
P2
P1
P3
P4
P5
P1
P4
P5
P4
0
3
5
8
9
12
15
17
20
22
24
(c)
Arr
Burst
SRTF Comp
SRTF TAT
SRTF Wait
RR Comp
RR TAT
RR Wait
P1
0
8
11
11
3
17
17
9
P2
3
2
5
2
0
5
2
0
P3
4
1
6
2
1
9
5
4
P4
5
8
24
19
11
24
19
11
P5
8
5
16
8
3
22
14
9
Avg
8.4
3.6
11.4
6.4
(d) I would choose round robin. These are people typing at terminals, so what they notice is how long it
takes until something happens on the screen. P4 arrives at 5 and under SRTF it does not get the CPU at all
until 16, which is 11 ms. Under RR it first runs at 9, so 4 ms. SRTF also has the problem that a long job can
be pushed back over and over if short ones keep coming.
If the quantum is cut to 1 ms everyone gets a turn sooner, but there are far more context switches and in
real life each one costs something, so more of the CPU goes to overhead. If the quantum is very large
nobody ever gets preempted and RR is just FCFS.
Problem 2
(a) 8, 10, 13, 16
(b)
T1: load  r1 = x        r1 = 5
T2: load  r2 = x        r2 = 5
T2: r2 = r2 * 2         r2 = 10
T2: store x = r2        x = 10
T1: r1 = r1 + 3         r1 = 8
T1: store x = r1        x = 8     <- T2's doubling is lost
(c)
mutex m;
T1: lock(m);            T2: lock(m);
    x = x + 3;              x = x * 2;
    unlock(m);              unlock(m);
CSC 240 Operating Systems  |  Problem Set 2  |  Candidate 4102  |  Attempt 1, received 2026-02-11 21:14 ET
Page 1 of 3

--- page 2 of 26 ---
Values still possible: 13 and 16.
Problem 3
(a) empty = 8 (counts free slots). full = 0 (counts slots with a job in them). mutex = 1 (protects buffer, in
and out).
(b)
void producer(job j) {            job consumer() {
    wait(empty);                      wait(full);
    wait(mutex);                      wait(mutex);
    buffer[in] = j;                   job j = buffer[out];
    in = (in + 1) % N;                out = (out + 1) % N;
    signal(mutex);                    signal(mutex);
    signal(full);                     signal(empty);
}                                     return j;
                                  }
(c) It works until the buffer is full. Then a producer takes mutex, and waits on empty, which is 0, so it goes
to sleep still holding mutex. A consumer gets past wait(full) because there are 8 jobs, but then stops at
wait(mutex). The only thing that can wake the producer is signal(empty) and the only thread that can do
that is a consumer, who needs the mutex the producer is holding. Both wait forever = deadlock. The other
producer gets stuck on mutex as well.
Problem 4
(a) Need = Max - Allocation
A
B
C
P0
5
5
1
P1
3
0
0
P2
4
0
1
P3
1
1
3
P4
3
5
3
(b) Safe. Sequence P3, P2, P1, P4, P0.
Finishes
Work afterwards
(start)
3 2 3
P3
5 3 5
P2
7 4 6
P1
7 5 7
P4
8 7 10
P0
10 7 13
(c) Request (0,1,2) is within P4's need (3,5,3) and within available (3,2,3). Pretend to grant it: available =
(3,1,1), P4 allocation = (1,3,5), P4 need = (3,4,1). Now only P1 can run (needs 3,0,0). It gives back (0,1,1) so
work = (3,2,2). P0 needs 5 A, P2 needs 4 A, P3 needs 3 C, P4 needs 4 B. None of them fit. The state is
unsafe so the request is NOT granted and P4 waits.
CSC 240 Operating Systems  |  Problem Set 2  |  Candidate 4102  |  Attempt 1, received 2026-02-11 21:14 ET
Page 2 of 3

--- page 3 of 26 ---
(d) Deadlocked means a set of processes is already stuck, each waiting for something held by another one
in the set. Unsafe only means there is no order in which the OS can be sure everyone finishes. Processes
might not ask for their maximum, or might give something back early, so an unsafe state may never turn
into a deadlock.
CSC 240 Operating Systems  |  Problem Set 2  |  Candidate 4102  |  Attempt 1, received 2026-02-11 21:14 ET
Page 3 of 3

--- page 4 of 26 ---
Question 1
a) SRTF (preemptive)
P1
P2
P3
P1
P5
P4
0-3
3-5
5-6
6-11
11-16
16-24
b) RR q=3
P1
P1
P2
P3
P4
P1
P5
P4
P5
P4
0-3
3-6
6-8
8-9
9-12
12-14
14-17
17-20
20-22
22-24
At t=3 P1 used up its quantum and P2 arrived. I put P1 back in the queue and then P2, so P1 goes
again. Same at t=12 the queue is P1, P5, P4.
c) SRTF
Process
Completion
Turnaround
Waiting
P1
11
11
3
P2
5
2
0
P3
6
2
1
P4
24
19
11
P5
16
8
3
Average
8.4
3.6
RR
Process
Completion
Turnaround
Waiting
P1
14
14
6
P2
8
5
3
P3
9
5
4
P4
24
19
11
P5
22
14
9
Average
11.4
6.6
d) SRTF is the better choice because its average waiting time is 3.6 ms and round robin is 6.6 ms,
and the turnaround is better too (8.4 against 11.4). It has been proven to be optimal. With a 1 ms
quantum round robin would be switching nearly every ms and a lot of time would be lost saving
and loading registers. With a huge quantum every process would finish in its first turn so it
becomes first come first served.
Question 2
a) Final value can be 16 (T1 then T2), 13 (T2 then T1) or 8 (if they overlap and T1 writes last).
CSC 240 Operating Systems  |  Problem Set 2  |  Candidate 4105  |  Attempt 1, received 2026-02-12 19:40 ET
Page 1 of 3

--- page 5 of 26 ---
b)
Step
T1
T2
x in memory
1
load x (gets 5)
5
2
load x (gets 5)
5
3
add 3 (has 8)
5
4
multiply by 2 (has 10)
5
5
store 10
10
6
store 8
8
c)
pthread_mutex_t lock = PTHREAD_MUTEX_INITIALIZER;
void *t1(void *a) {
    pthread_mutex_lock(&lock);
    x = x + 3;
    pthread_mutex_unlock(&lock);
}
void *t2(void *a) {
    pthread_mutex_lock(&lock);
    x = x * 2;
    pthread_mutex_unlock(&lock);
}
Now the only value possible is 16, because T1 was started first so it gets the lock first, and T2 has
to wait for it to be done.
Question 3
a) empty = 8, number of open slots. full = 0, number of jobs waiting. mutex = 1, so just one thread
touches the buffer.
b)
producer(job) {
    wait(empty)
    wait(mutex)
    buffer[in] = job
    in = (in + 1) % 8
    signal(mutex)
    signal(full)
}
consumer() {
    wait(full)
    wait(mutex)
    job = buffer[out]
    out = (out + 1) % 8
    signal(mutex)
    signal(empty)
    print(job)
}
CSC 240 Operating Systems  |  Problem Set 2  |  Candidate 4105  |  Attempt 1, received 2026-02-12 19:40 ET
Page 2 of 3

--- page 6 of 26 ---
c) When the buffer is full the producer takes the mutex and then goes to sleep on empty with the
mutex still in its hand. It stays asleep until one of the consumers takes a job out and signals empty,
and then it wakes up and carries on. So it still works, but it is slower because the mutex is held for
longer than it has to be.
Question 4
a) Need matrix
A
B
C
P0
5
5
1
P1
3
0
0
P2
4
0
1
P3
1
1
3
P4
3
5
3
b) Yes it is safe. P1, P3, P2, P4, P0
Process
Work before
Need
Work after
P1
3,2,3
3,0,0
3,3,4
P3
3,3,4
1,1,3
5,4,6
P2
5,4,6
4,0,1
7,5,7
P4
7,5,7
3,5,3
8,7,10
P0
8,7,10
5,5,1
10,7,13
c) The request is (0,1,2). P4 need is (3,5,3), so it is not asking for more than it said it would.
Available is (3,2,3) so there is enough. After granting: Available = (3,1,1), Allocation P4 = (1,3,5),
Need P4 = (3,4,1). Nothing went negative so the request can be granted.
d) In a deadlock the processes are in a circular wait, each is holding something that the next one
needs, and none can move. An unsafe state is when the OS can not find an order that guarantees
everybody finishes. A deadlock could happen from there but it does not have to.
CSC 240 Operating Systems  |  Problem Set 2  |  Candidate 4105  |  Attempt 1, received 2026-02-12 19:40 ET
Page 3 of 3

--- page 7 of 26 ---
1. CPU scheduling
1a. Shortest job first. P1 is the only one there at time 0 so it runs, and then I pick the shortest of whoever is
waiting each time.
P1
P3
P2
P5
P4
0
8
9
11
16
24
1b. Round robin with quantum 3.
P1
P2
P1
P3
P4
P5
P1
P4
P5
P4
0
3
5
8
9
12
15
17
20
22
24
1c.
1a compl.
1a turnaround
1a waiting
1b compl.
1b turnaround
1b waiting
P1
8
8
0
17
17
9
P2
11
8
6
5
2
0
P3
9
5
4
9
5
4
P4
24
19
11
24
19
11
P5
16
8
3
22
14
9
mean
9.6
4.8
11.4
6.6
1d. Round robin. For interactive users the thing that matters is response time: how long from pressing Enter
until the process first gets on the CPU. In my charts P2 arrives at 3 and has to sit until 9 in the first one
because P1 will not let go, but in round robin it runs right away at 3. P4 waits until 16 in the first one and
until 9 in round robin. A quantum of 1 ms improves response more but you pay for a lot more context
switches, and a quantum longer than the longest burst turns it into FCFS.
2. Race condition
2a. x can end as 8, 10, 13 or 16. 13 and 16 are when one thread finishes before the other begins. 8 and 10
are when both read 5 and the last one to store wins.
2b.
1  T1  LOAD  R1, x     ; R1 = 5
2  T2  LOAD  R2, x     ; R2 = 5
3  T1  ADD   R1, 3     ; R1 = 8
4  T2  MUL   R2, 2     ; R2 = 10
5  T2  STORE x, R2     ; x = 10
6  T1  STORE x, R1     ; x = 8
2c.
T1:  acquire(L)       T2:  acquire(L)
     x = x + 3             x = x * 2
     release(L)            release(L)
13 and 16 are still possible. The lock stops them from overlapping, but it does not decide who gets there
first. If T1 goes first it is (5+3)*2 = 16, if T2 goes first it is 5*2+3 = 13.
3. Bounded buffer
3a. empty starts at 0, full starts at 8, mutex starts at 1.
CSC 240 Operating Systems  |  Problem Set 2  |  Candidate 4109  |  Attempt 1, received 2026-02-12 22:31 ET
Page 1 of 2

--- page 8 of 26 ---
3b.
void add_job(job j)
{
    wait(empty);
    wait(mutex);
    buffer[in] = j;
    in = (in + 1) % N;
    signal(mutex);
    signal(full);
}
job take_job(void)
{
    job j;
    wait(full);
    wait(mutex);
    j = buffer[out];
    out = (out + 1) % N;
    signal(mutex);
    signal(empty);
    return j;
}
3c. Deadlock when all 8 slots are in use. The producer gets mutex, then blocks on wait(empty) without
letting mutex go. Consumers get through wait(full) but are blocked on wait(mutex), so none of them can
ever reach signal(empty), which is the only thing the producer is waiting for. It may run fine for days before
this, because it only happens once the buffer fills up.
4. Banker's algorithm
4a.
Need
A
B
C
P0
4
5
1
P1
3
0
0
P2
4
0
1
P3
1
1
3
P4
3
5
3
4b. Safe, sequence is P1, P3, P2, P0, P4.
Work = (3,2,3)
P1 done: Work = (3,3,4)
P3 done: Work = (5,4,6)
P2 done: Work = (7,5,7)
P0 done: Work = (9,5,10)
P4 done: Work = (10,7,13)
4c. (0,1,2) <= Need of P4 (3,5,3), yes. (0,1,2) <= Available (3,2,3), yes. New state: Available (3,1,1), P4 Allocation
(1,3,5), P4 Need (3,4,1). Run safety again: P1 can finish, Work = (3,2,2). After that P0 needs 4 of A and there
are 3, P2 also needs 4 of A, P3 needs 3 of C and there are 2, P4 needs 4 of B and there are 2. Stuck, so it is
unsafe. Do not grant, P4 has to wait.
4d. Unsafe means the OS cannot guarantee that everyone will be able to finish, if they all ask for their
maximum. It may still turn out fine if some process does not ask for all of it.
CSC 240 Operating Systems  |  Problem Set 2  |  Candidate 4109  |  Attempt 1, received 2026-02-12 22:31 ET
Page 2 of 2

--- page 9 of 26 ---
CSC 240 PROBLEM SET 2
PROBLEM 1
a) SRTF
| P1  | P2  | P3  | P1   | P5    | P4    |
0     3     5     6      11      16      24
b) RR, q=3
| P1 | P2 | P1 | P3 | P4 | P5 | P1 | P4 | P5 | P4 |
0    3    5    8    9    12   15   17   20   22   24
c) turnaround = completion - arrival, waiting = completion - burst
          SRTF                     RR
      comp  turn  wait       comp  turn  wait
P1     11    11     3         17    17     9
P2      5     2     3          5     2     3
P3      6     2     5          9     5     8
P4     24    19    16         24    19    16
P5     16     8    11         22    14    17
avg          8.4   7.6              11.4  10.6
d) RR. With people logged in interactively you want everybody to get a little CPU
soon after they ask for it, even if each job takes longer to finish altogether.
SRTF can leave a big job sitting there with no response for as long as small jobs
keep showing up. If q goes to 1 then response is better but there is more context
switch overhead. If q is very big it behaves the same as FCFS because nobody gets
interrupted.
PROBLEM 2
a) 5, 8, 10, 13, 16
b)
T1 load x    (reg = 5)
T2 load x    (reg = 5)
T2 mul 2     (reg = 10)
T1 add 3     (reg = 8)
T2 store     (x = 10)
T1 store     (x = 8)
c)
mutex m1, m2;
thread 1:            thread 2:
  lock(m1);            lock(m2);
  x = x + 3;           x = x * 2;
  unlock(m1);          unlock(m2);
Now it can be 13 or 16 and nothing else. Mutexes make each update happen in one
piece, but which thread goes first is up to the scheduler.
PROBLEM 3
a) empty = 8 (free slots)
full = 0 (filled slots)
mutex = 1 (one at a time in the buffer)
CSC 240 Operating Systems  |  Problem Set 2  |  Candidate 4113  |  Attempt 1, received 2026-02-12 17:05 ET
Page 1 of 2

--- page 10 of 26 ---
b)
producer:                     consumer:
  wait(empty);                  wait(full);
  wait(mutex);                  wait(mutex);
  buffer[in] = job;             job = buffer[out];
  in = (in + 1) % N;            out = (out + 1) % N;
  signal(mutex);                signal(mutex);
  signal(full);                 return job;
c) Deadlock, but only at the moment the buffer is full. Producer locks mutex, then
waits for an empty slot while it still has mutex. To make an empty slot a consumer
has to get mutex, and it can't, because the producer has it. So the producer waits
on the consumer and the consumer waits on the producer.
PROBLEM 4
a) Need
      A  B  C
P0    5  5  1
P1    3  0  0
P2    4  0  1
P3    1  1  3
P4    3  5  3
b) safe, <P1, P2, P3, P0, P4>
start        3 2 3
after P1     3 3 4
after P2     5 4 5
after P3     7 5 7
after P0     9 5 10
after P4    10 7 13
c) request 0 1 2 <= need 3 5 3 ok
request 0 1 2 <= available 3 2 3 ok
if granted: available 3 1 1, P4 has 1 3 5, P4 needs 3 4 1
P1 can finish, then work = 3 2 2
P0 no (A), P2 no (A), P3 no (C), P4 no (B)
no safe sequence so refuse the request and P4 has to wait.
d) Deadlock: processes are blocked right now, each one waiting for a resource
another one in the group holds, and it will not clear by itself. Unsafe: nobody is
necessarily blocked yet, there is just no guaranteed order for finishing. Every
deadlock is unsafe but not every unsafe state is a deadlock.
CSC 240 Operating Systems  |  Problem Set 2  |  Candidate 4113  |  Attempt 1, received 2026-02-12 17:05 ET
Page 2 of 2

--- page 11 of 26 ---
1
a. SRTF
P1
P2
P3
P1
P5
P1
P4
0-3
3-5
5-6
6-8
8-13
13-16
16-24
At 8 P5 comes in with burst 5 and P1 is burst 8 so P5 is shorter and takes over.
b. RR (used 4 for the quantum)
P1
P2
P3
P1
P4
P5
P4
P5
0-4
4-6
6-7
7-11
11-15
15-19
19-23
23-24
c.
TAT (SRTF)
Wait (SRTF)
TAT (RR)
Wait (RR)
P1
16
8
11
3
P2
2
0
3
1
P3
2
1
3
2
P4
19
11
18
10
P5
5
0
16
11
d. SRTF because the total turnaround is lower so it is faster overall. If you make the quantum 1
then there is a lot of context switching and it is slow.
2
a. 16 if T1 goes first and 13 if T2 goes first.
b. (did not get to this one)
c.
T1:                     T2:
 r = x + 3;              r = x * 2;
 lock(m);                lock(m);
 x = r;                  x = r;
 unlock(m);              unlock(m);
With the lock it will always be 16.
3
a. empty = 8, full = 0, mutex = 0 (because nobody is using it at the start)
CSC 240 Operating Systems  |  Problem Set 2  |  Candidate 4118  |  Attempt 1, received 2026-02-12 23:52 ET
Page 1 of 2

--- page 12 of 26 ---
b.
producer()                     consumer()
{                              {
  wait(empty);                   wait(full);
  wait(mutex);                   wait(mutex);
  buffer[in] = job;              job = buffer[out];
  signal(mutex);                 out = (out + 1) % N;
  in = (in + 1) % N;             signal(mutex);
  signal(full);                  signal(empty);
}                              }
c. Then you get a race condition, because two producers could be in the buffer at the same time
and overwrite each other's job.
4
a.
A
B
C
P0
5
5
1
P1
3
0
0
P2
4
0
1
P3
1
1
3
P4
3
5
3
b. It is safe: P1, P3, P2, P0, P4
c. 0,1,2 is less than need 3,5,3 and it is less than available 3,2,3, so yes it can be granted.
d. They are the same thing really. Unsafe is the name the banker's algorithm uses for a deadlock.
CSC 240 Operating Systems  |  Problem Set 2  |  Candidate 4118  |  Attempt 1, received 2026-02-12 23:52 ET
Page 2 of 2

--- page 13 of 26 ---
Problem 1: Scheduling
(a) SRTF
P1
P2
P3
P2
P1
P5
P4
0
3
4
5
6
11
16
24
At t=4 P3 arrives with burst 1 and P2 has 1 left, so I let the new one go.
(b) RR, quantum 3 ms
P1
P2
P1
P3
P4
P5
P1
P4
P5
P4
0
3
5
8
9
12
15
17
20
22
24
Ready queue after each slice: [P2 P1] [P1 P3 P4] [P3 P4 P5 P1] [P4 P5 P1] [P5 P1 P4] [P1 P4 P5] [P4 P5] [P5
P4] [P4] [ ]
(c)
Proc
SRTF C
SRTF TAT
SRTF W
RR C
RR TAT
RR W
P1
11
11
3
17
17
9
P2
6
3
1
5
2
0
P3
5
1
0
9
5
4
P4
24
19
11
24
19
11
P5
16
8
3
22
14
9
Avg
8.4
3.6
11.4
6.6
(d) Round robin, even though its averages are worse. Interactive users care about the first response. The
biggest gap between arriving and first getting the CPU is 4 ms in my RR chart (P3, P4 and P5 all have 4) but in
SRTF P4 is left for 11 ms. Quantum of 1 ms: first response gets better still, but there are about three times as
many switches, and on a real machine that is overhead. Quantum very large: no process is ever interrupted, so
it is FCFS and short jobs get stuck behind long ones.
Problem 2: Race
(a) Four values: 16 (T1 all the way, then T2), 13 (T2 all the way, then T1), 10 (both load 5, T2 stores last), 8
(both load 5, T1 stores last).
(b)
#
Thread
Operation
r1
r2
x
1
T1
load r1, x
5
5
2
T2
load r2, x
5
5
5
3
T1
add r1, 3
8
5
5
4
T1
store x, r1
8
5
8
5
T2
mul r2, 2
8
10
8
6
T2
store x, r2
8
10
10
CSC 240 Operating Systems  |  Problem Set 2  |  Candidate 4121  |  Attempt 2, received 2026-02-12 20:47 ET
Page 1 of 3

--- page 14 of 26 ---
One of the updates has been lost.
(c)
lock_t m;
T1:  lock(&m);  x = x + 3;  unlock(&m);
T2:  lock(&m);  x = x * 2;  unlock(&m);
Possible values are now 13 and 16. The lock makes the two updates take turns, but it says nothing about the
order, and adding then doubling is not the same as doubling then adding.
Problem 3: Print queue
(a) empty: 8, the slots free to write. full: 0, the jobs ready to print. mutex: 1, lets one thread at a time use
buffer/in/out.
(b)
void producer(job_t j) {
    wait(&empty);
    wait(&mutex);
    buffer[in] = j;
    in = (in + 1) % N;
    signal(&mutex);
    signal(&full);
}
job_t consumer(void) {
    wait(&full);
    wait(&mutex);
    job_t j = buffer[out];
    out = (out + 1) % N;
    signal(&mutex);
    signal(&full);
    return j;
}
(c) If the buffer is not full there is no difference. Once it is full, the producer that has just taken mutex blocks
on empty and keeps mutex while it sleeps. Each consumer then blocks on mutex before it can remove
anything, so empty is never signalled. The producer is waiting for a consumer, the consumers are waiting for
the producer: deadlock.
Problem 4: Banker's
(a)
Need
A
B
C
P0
5
5
1
P1
3
0
0
P2
4
0
1
P3
1
1
3
P4
3
5
3
CSC 240 Operating Systems  |  Problem Set 2  |  Candidate 4121  |  Attempt 2, received 2026-02-12 20:47 ET
Page 2 of 3

--- page 15 of 26 ---
(b) Safe: <P3, P1, P2, P0, P4>
Work
Start
(3, 2, 3)
+ P3 (2,1,2)
(5, 3, 5)
+ P1 (0,1,1)
(5, 4, 6)
+ P2 (2,1,1)
(7, 5, 7)
+ P0 (2,0,3)
(9, 5, 10)
+ P4 (1,2,3)
(10, 7, 13)
(c) Request (0,1,2) is not more than Need (3,5,3) and not more than Available (3,2,3), so try it. Available
becomes (3,1,1) and P4 now holds (1,3,5). P4 still needs (3,5,3). P1 can finish and Work goes to (3,2,2). P0
and P2 are short of A, P3 is short of C, P4 is short of B and C. No way to finish everyone, so it is unsafe, and
the request must be refused for now.
(d) Deadlock is when there is already a cycle, and each process in it is blocked waiting for something the next
one is holding. Unsafe is the step before that: the cycle has not formed yet, but it is going to, and the system
will end up deadlocked.
CSC 240 Operating Systems  |  Problem Set 2  |  Candidate 4121  |  Attempt 2, received 2026-02-12 20:47 ET
Page 3 of 3

--- page 16 of 26 ---
Operating Systems, Problem Set 2
1 Scheduling
(a) Shortest remaining time first. Remaining times at each decision: t=3, P1 has 5, P2 has 2, so
P2. t=4, P2 has 1 and P3 has 1, the running process keeps the CPU. t=5, P3 has 1. t=6, P1 has
5, P4 has 8. t=8, P1 has 3, P5 has 5, P1 continues. t=11, P5 has 5, P4 has 8.
P1
P2
P3
P1
P5
P4
0
3
5
6
11
16
24
(b) Round robin, quantum 3.
P1
P2
P1
P3
P4
P5
P1
P4
P5
P4
0
3
5
8
9
12
15
17
20
22
24
(c) Turnaround T = completion - arrival; waiting W = T - burst.
P1
P2
P3
P4
P5
Mean
SRTF completion
11
5
6
24
16
SRTF T
11
2
2
19
8
8.4
SRTF W
3
0
1
11
3
3.6
RR completion
17
5
9
24
22
RR T
17
2
5
19
14
11.4
RR W
9
0
4
11
9
6.6
(d) I would choose round robin. The measure that fits a terminal session is response time, from
arrival to first run. From the charts, SRTF gives 0, 0, 1, 11, 3 (mean 3.0) and round robin gives
0, 0, 4, 4, 4 (mean 2.4). More important than the mean is the worst case, 4 ms against 11 ms.
SRTF also needs to know burst lengths ahead of time, which a terminal server does not.
Cutting the quantum to 1 ms would shorten the wait for a first turn again, but it multiplies the
number of context switches, and once the switch time is a noticeable part of 1 ms the CPU is
mostly doing bookkeeping.
2 Race condition
(a) Serial executions give 16 and 13. If both threads load 5 before either one stores, the last
store wins, and that leaves 8. So the set is {8, 13, 16}.
(b)
T1.load    r1 <- 5
T2.load    r2 <- 5
T2.compute r2 <- 10
T2.store   x  <- 10
T1.compute r1 <- 8
T1.store   x  <- 8
CSC 240 Operating Systems  |  Problem Set 2  |  Candidate 4127  |  Attempt 1, received 2026-02-15 22:48 ET
Page 1 of 3

--- page 17 of 26 ---
(c)
T1: acquire(m); x = x + 3; release(m);
T2: acquire(m); x = x * 2; release(m);
The final value is 13 or 16. Mutual exclusion makes each read-modify-write indivisible with
respect to the other one. It does not impose an order on them, so both serial results remain. If
we needed 16 every time we would have to make T2 wait for T1, for instance with a
semaphore that starts at 0.
3 Bounded buffer
(a) slots = 8 (free positions), jobs = 0 (occupied positions), mutex = 1 (exclusive access to
buffer, in and out).
(b)
producer(j):                    consumer():
    wait(slots)                     wait(jobs)
    wait(mutex)                     wait(mutex)
    buffer[in] = j                  j = buffer[out]
    in = (in + 1) mod N             out = (out + 1) mod N
    signal(jobs)                    signal(slots)
    signal(mutex)                   signal(mutex)
                                    return j
I signal the counter before I let go of the mutex. A thread that wakes up then has to wait a
moment for the mutex, but a signal never blocks, so this cannot deadlock.
(c) Suppose all eight positions are occupied, so slots = 0. The producer passes wait(mutex) and
blocks in wait(slots) while it owns the mutex. A consumer passes wait(jobs) and blocks in
wait(mutex). Only a consumer can signal slots, and it has to pass the mutex to get there.
Neither can go on, so this is a deadlock, and every other producer and consumer that turns up
joins it. While the buffer has free positions the swap makes no difference, and that is why
testing might miss it.
4 Banker's algorithm
(a)
Need
A
B
C
P0
5
5
1
P1
3
0
0
P2
4
0
1
P3
1
1
3
P4
3
5
3
(b) The state is safe. One sequence is P3, P1, P2, P4, P0, with Work = (3,2,3), (5,3,5), (5,4,6),
(7,5,7), (8,7,10), (10,7,13).
(c) The request (0,1,2) does not exceed Need (3,5,3) or Available (3,2,3), so grant it
provisionally: Available = (3,1,1), Allocation of P4 = (1,3,5), Need of P4 = (3,4,1). P1 can
CSC 240 Operating Systems  |  Problem Set 2  |  Candidate 4127  |  Attempt 1, received 2026-02-15 22:48 ET
Page 2 of 3

--- page 18 of 26 ---
complete and Work = (3,2,2). Then P0 and P2 lack A, P3 lacks C, P4 lacks B. The algorithm
stops with four processes unfinished. The provisional state is unsafe, so the request is refused
and P4 is made to wait, with the old state restored.
(d) In a deadlock there is a set of processes in which each one is blocked on a resource held by
another in the set, and nothing inside the set can change that. An unsafe state is weaker. It says
that if every process asked for its full remaining need at once, the system could not satisfy
them all in any order. They may not all do this, so deadlock is possible from an unsafe state but
not certain.
CSC 240 Operating Systems  |  Problem Set 2  |  Candidate 4127  |  Attempt 1, received 2026-02-15 22:48 ET
Page 3 of 3

--- page 19 of 26 ---
Problem 1
a) SRTF
P1 (0-3)  |  P2 (3-5)  |  P3 (5-6)  |  P1 (6-11)  |  P5 (11-16)  |  P4 (16-24)
b) RR q = 3
P1 (0-3)  |  P2 (3-5)  |  P1 (5-8)  |  P3 (8-9)  |  P5 (9-12)  |  P4 (12-15)  |  P1 (15-17)  |  P5 (17-19)  |
 P4 (19-24)
(P4 has 2 turns in a row at the end, nobody else is left)
c)
SRTF compl
SRTF turnaround
SRTF waiting
RR compl
RR turnaround
RR waiting
P1
11
11
3
17
17
9
P2
5
2
0
5
2
0
P3
6
2
1
9
5
4
P4
24
19
11
24
19
11
P5
16
8
3
19
11
5
AVG
8.4
3.6
10.8
5.8
d) Round robin. Nobody can be starved, everybody gets a turn within one trip around the queue. With
SRTF P4 shows up at 5 and is ignored till 16. With RR it gets on at 12, and it could be a lot worse
than 16 if short jobs kept arriving. Quantum 1 = more responsive but way more context switches.
Quantum really big = same as FCFS.
Problem 2
a) 8, 10, 13, 16
b) T1 reads x and T2 also reads x before T1 has written its answer. So they are both working from
the old value, and whoever writes last wipes out the other one. That is how you get 8 and lose the
times 2.
c)
Lock L;
T1                      T2
L.acquire();            L.acquire();
x = x + 3;              x = x * 2;
L.release();            L.release();
It can still be 13 or 16.
Problem 3
a) empty = 8 free slots, full = 0 jobs in the buffer, mutex = 1 for taking turns at the buffer
CSC 240 Operating Systems  |  Problem Set 2  |  Candidate 4130  |  Attempt 1, received 2026-02-13 01:57 ET
Page 1 of 2

--- page 20 of 26 ---
b)
producer(job)
    wait(empty)
    buffer[in] = job
    in = (in + 1) % N
    signal(full)
consumer()
    wait(full)
    wait(mutex)
    job = buffer[out]
    out = (out + 1) % N
    signal(mutex)
    signal(empty)
    return job
The producer doesn't need the mutex because wait(empty) already makes sure there is a free slot for
it to write in. The consumers need it because there are three of them.
c) In the version in the question, the producer would have the mutex and then be stuck on
wait(empty) if the buffer is full. The consumers need the mutex to take a job out, so they get stuck
too, and nobody can ever signal empty. Deadlock. Only happens when the buffer is full.
Problem 4
a)
A
B
C
P0
5
5
1
P1
3
0
0
P2
4
0
1
P3
1
1
3
P4
3
5
3
b) Safe. Order P1 - P3 - P2 - P0 - P4
           A   B   C
avail      3   2   3
P1 done    3   3   4
P3 done    5   4   6
P2 done    7   5   8
P0 done    9   5  11
P4 done   10   7  14
c) Need of P4 is 3,5,3 so 0,1,2 is allowed. Available is 3,2,3 so there is enough. Try it: available 3,1,1
/ P4 alloc 1,3,5 / P4 need 3,4,1. P1 can go, work is 3,2,2. Then P0 needs 5 A no, P2 needs 4 A no,
P3 needs 3 C no, P4 needs 4 B no. Unsafe, so P4 doesn't get it and has to wait.
d) Unsafe = it could go wrong. There is no order where you can promise that everybody finishes, but
if you get lucky and a process gives something back early it is fine. Deadlock = it has gone wrong. A
group of processes are each waiting on something another one in the group has, and none of them
can give it up.
CSC 240 Operating Systems  |  Problem Set 2  |  Candidate 4130  |  Attempt 1, received 2026-02-13 01:57 ET
Page 2 of 2

--- page 21 of 26 ---
Problem 1
(a)
P1
P2
P3
P1
P5
P4
0
3
5
6
11
16
24
(b)
P1
P2
P1
P3
P4
P5
P1
P4
P5
P4
0
3
5
8
9
12
15
17
20
22
24
(c) Waiting time is how long the process waits before it starts (start - arrival).
SRTF
Completion
Turnaround
Waiting
P1
11
11
0
P2
5
2
0
P3
6
2
1
P4
24
19
11
P5
16
8
3
Average
8.4
3.0
Round robin
Completion
Turnaround
Waiting
P1
17
17
0
P2
5
2
0
P3
9
5
4
P4
24
19
4
P5
22
14
4
Average
11.4
2.4
(d) Round robin, because a user at a terminal wants to see their program start to do something. On
average a process waits 2.4 ms before it first gets the CPU in round robin, but 3.0 ms with SRTF, and
P4 goes from 11 down to 4. If the quantum is 1 ms there will be many more context switches, which
waste time. If it is very large it turns into FCFS.
Problem 2
(a) The race condition values are 8 and 10. It is 8 when T1 writes last and 10 when T2 writes last.
CSC 240 Operating Systems  |  Problem Set 2  |  Candidate 4134  |  Attempt 1, received 2026-02-13 00:08 ET
Page 1 of 3

--- page 22 of 26 ---
(b)
T1  R1 = x         (5)
T2  R2 = x         (5)
T1  R1 = R1 + 3    (8)
T2  R2 = R2 * 2    (10)
T2  x = R2         x is 10
T1  x = R1         x is 8
(c)
mutex_lock(&m);         mutex_lock(&m);
x = x + 3;              x = x * 2;
mutex_unlock(&m);       mutex_unlock(&m);
   (T1)                    (T2)
After this the answer is 16 or 13. Either thread can be the first to get the lock, so both orders can
happen, and the order changes the answer.
Problem 3
(a) empty is 8 because all 8 slots are empty at the start. full is 0 because there are no jobs yet. mutex is
1.
(b)
producer:                         consumer:
    wait(full);                       wait(empty);
    wait(mutex);                      wait(mutex);
    buffer[in] = job;                 job = buffer[out];
    in = (in + 1) % N;                out = (out + 1) % N;
    signal(mutex);                    signal(mutex);
    signal(empty);                    signal(full);
The producer waits if it is full and the consumer waits if it is empty.
(c) There will be a deadlock when the buffer is full. The producer has locked the mutex and then it
goes to sleep waiting for an empty slot, and it does not unlock the mutex before it sleeps. So the whole
program hangs.
Problem 4
(a)
Need
A
B
C
P0
5
5
1
P1
3
0
0
P2
4
0
1
P3
1
1
3
P4
3
5
3
CSC 240 Operating Systems  |  Problem Set 2  |  Candidate 4134  |  Attempt 1, received 2026-02-13 00:08 ET
Page 2 of 3

--- page 23 of 26 ---
(b) Safe. P1, P3, P2, P4, P0
Process
Max returned
Work
-
-
3, 2, 3
P1
3, 1, 1
6, 3, 4
P3
3, 2, 5
9, 5, 9
P2
6, 1, 2
15, 6, 11
P4
4, 7, 6
19, 13, 17
P0
7, 5, 4
26, 18, 21
When a process finishes it returns everything, so I added its Max.
(c) Request (0,1,2) is less than need (3,5,3) and less than available (3,2,3). If we give it, available is
(3,1,1), P4 has (1,3,5) and still needs (3,4,1). Now P4 needs 4 of B and only 1 is available, so P4 can not
finish. Request is denied.
(d) A deadlock is when a group of processes are all stuck waiting for each other's resources, and none
of them can continue. An unsafe state is when the system is running low on resources.
CSC 240 Operating Systems  |  Problem Set 2  |  Candidate 4134  |  Attempt 1, received 2026-02-13 00:08 ET
Page 3 of 3

--- page 24 of 26 ---
Problem 1
(a) SRTF
P1
P2
P3
P1
P5
P4
0
3
5
6
11
16
24
(b) Round robin (q=3)
P1
P2
P1
P3
P4
P5
P1
P4
P5
P4
0
3
5
8
9
12
15
17
20
22
24
(c) TAT = completion - arrival, WT = TAT - burst
PID
Arrival
Burst
SRTF end
TAT
WT
RR end
TAT
WT
P1
0
8
11
11
3
17
17
9
P2
3
2
5
2
0
5
2
0
P3
4
1
6
2
1
9
5
4
P4
5
8
24
19
11
24
19
11
P5
8
5
16
8
3
22
14
9
avg
8.4
3.6
11.4
6.6
(d) RR for this server. Response time is what an interactive user feels, and with RR every process is
guaranteed to get the CPU after at most one slice from each process in front of it. SRTF makes no promise
like that, and a long job can starve. At q = 1 ms you get the best response but the most context switches, so
throughput drops when switches are not free. At a very large q there is no preemption any more and RR is
FCFS.
Problem 2
(a) {8, 10, 13, 16}
(b)
time  T1                 T2                 x
 1    lw   r1, x                            5     r1=5
 2                       lw   r2, x         5     r2=5
 3                       sll  r2, r2, 1     5     r2=10
 4                       sw   r2, x         10
 5    addi r1, r1, 3                        10    r1=8
 6    sw   r1, x                            8
(c)
mutex_t mx;
void t1() { lock(&mx); x += 3; unlock(&mx); }
void t2() { lock(&mx); x *= 2; unlock(&mx); }
13 or 16. The lock serialises the updates, but whichever thread the scheduler runs first gets the lock first,
and the two orders give different answers: (5*2)+3 and (5+3)*2.
Problem 3
(a) space = 8: free slots left. items = 0: jobs waiting to print. mtx = 1: mutual exclusion on the ring buffer.
CSC 240 Operating Systems  |  Problem Set 2  |  Candidate 4139  |  Attempt 1, received 2026-02-14 16:20 ET
Page 1 of 3

--- page 25 of 26 ---
(b)
void put(job_t j) {               // called inside mtx
    buffer[in] = j;  in = (in + 1) % N;
}
job_t get(void) {                 // called inside mtx
    job_t j = buffer[out];  out = (out + 1) % N;  return j;
}
void producer(job_t j) {
    wait(space);
    wait(mtx);
    put(j);
    signal(mtx);
    signal(items);
}
job_t consumer(void) {
    wait(items);
    wait(mtx);
    job_t j = get();
    signal(mtx);
    signal(space);
    return j;
}
(c) Nothing goes wrong until space = 0. At that point a producer locks mtx and sleeps in wait(space) without
unlocking it. Consumers pass wait(items), because there are 8, and then block on mtx. signal(space) comes
after the mtx section in the consumer, so it never runs and the producer never wakes up. That is a deadlock
between the producer and all three consumers.
Problem 4
(a) Need = Max - Alloc
A
B
C
P0
5
5
1
P1
3
0
0
P2
3
0
1
P3
1
1
3
P4
3
5
3
(b) Safe. <P2, P1, P3, P0, P4>
Step
Need <= Work?
Work after
P2
3 0 1 <= 3 2 3
5 3 4
P1
3 0 0 <= 5 3 4
5 4 5
P3
1 1 3 <= 5 4 5
7 5 7
P0
5 5 1 <= 7 5 7
9 5 10
P4
3 5 3 <= 9 5 10
10 7 13
(c) (0,1,2) <= Need[P4] = (3,5,3) and <= Available = (3,2,3). Provisional state: Available (3,1,1), Alloc[P4] =
(1,3,5), Need[P4] = (3,4,1). Safety check: P1 (3,0,0) ok, Work (3,2,2). P2 (3,0,1) ok, Work (5,3,3). P3 (1,1,3)
ok, Work (7,4,5). P4 (3,4,1) ok, Work (8,7,10). P0 (5,5,1) ok, Work (10,7,13). All five finish, so the new state
is safe and the request is granted.
CSC 240 Operating Systems  |  Problem Set 2  |  Candidate 4139  |  Attempt 1, received 2026-02-14 16:20 ET
Page 2 of 3

--- page 26 of 26 ---
(d) Deadlock: a set of processes are blocked now, each on a resource that is held by another member of the
set. Unsafe: no completion order can be guaranteed if all of them claim their maximum. An unsafe state can
lead to deadlock, but processes often release early or never claim the maximum, so it does not have to.
CSC 240 Operating Systems  |  Problem Set 2  |  Candidate 4139  |  Attempt 1, received 2026-02-14 16:20 ET
Page 3 of 3
```
