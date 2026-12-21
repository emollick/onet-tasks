# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PS2\_feedback.docx

[Open the file](output/PS2_feedback.docx) · Word document, 50 KB

#### Candidate 4102

CSC 240 Operating Systems, Problem Set 2: marks and feedback. Received February 11, 9:14 p.m. On time.

| **Problem 1. Scheduling: 15.5 / 16** |        |             |        | **Problem 2. Race: 9 / 10** |        |           | **Problem 3. Queue: 12 / 12** |        |        | **Problem 4. Banker's: 12 / 12** |        |        |        |
|--------------------------------------|--------|-------------|--------|-----------------------------|--------|-----------|-------------------------------|--------|--------|----------------------------------|--------|--------|--------|
| **1a**                               | **1b** | **1c**      | **1d** | **2a**                      | **2b** | **2c**    | **3a**                        | **3b** | **3c** | **4a**                           | **4b** | **4c** | **4d** |
| 4 / 4                                | 4 / 4  | **4.5 / 5** | 3 / 3  | 4 / 4                       | 3 / 3  | **2 / 3** | 3 / 3                         | 6 / 6  | 3 / 3  | 3 / 3                            | 4 / 4  | 3 / 3  | 2 / 2  |

| **Total before penalty: 48.5 / 50** | **Late penalty: none** | **Final mark: 48.5 / 50** |
|-------------------------------------|------------------------|---------------------------|

##### Where you lost points, and how to put it right

[TABLE]

**What you did well.** In 3c you followed the deadlock to its cause: the only call that can wake the producer is signal(empty), and it sits behind the mutex the producer is holding. You also saw that the second producer gets stuck on the mutex.

**Practice before the next assignment.** Before you submit, go back over each question and check off everything it asks for. Where it says "and why", write at least one sentence that starts with "because".

#### Candidate 4105

CSC 240 Operating Systems, Problem Set 2: marks and feedback. Received February 12, 7:40 p.m. On time.

| **Problem 1. Scheduling: 13 / 16** |           |        |           | **Problem 2. Race: 7 / 10** |        |           | **Problem 3. Queue: 10 / 12** |        |           | **Problem 4. Banker's: 11 / 12** |        |           |        |
|------------------------------------|-----------|--------|-----------|-----------------------------|--------|-----------|-------------------------------|--------|-----------|----------------------------------|--------|-----------|--------|
| **1a**                             | **1b**    | **1c** | **1d**    | **2a**                      | **2b** | **2c**    | **3a**                        | **3b** | **3c**    | **4a**                           | **4b** | **4c**    | **4d** |
| 4 / 4                              | **3 / 4** | 5 / 5  | **1 / 3** | **3 / 4**                   | 3 / 3  | **1 / 3** | 3 / 3                         | 6 / 6  | **1 / 3** | 3 / 3                            | 4 / 4  | **2 / 3** | 2 / 2  |

| **Total before penalty: 41 / 50** | **Late penalty: none** | **Final mark: 41 / 50** |
|-----------------------------------|------------------------|-------------------------|

##### Where you lost points, and how to put it right

[TABLE]

##### Full credit for working on from your own figures: the true answers

| **1c** | Your round robin table is right for your own chart, so it earned full points. With the correct chart, P1 has completion 17, turnaround 17, waiting 9, and P2 has 5, 2, 0. The averages happen to be the same, 11.4 and 6.6. |
|--------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

**What you did well.** Your 4b table puts Work before, Need and Work after side by side for each process, so every step of the safe sequence can be checked at a glance.

**Practice before the next assignment.** When threads share data, do not stop at the first order that comes to mind. Write down what each thread holds, what it is waiting for and who could release it. That habit would have fixed 2a, 2c and 3c.

#### Candidate 4109

CSC 240 Operating Systems, Problem Set 2: marks and feedback. Received February 12, 10:31 p.m. On time.

| **Problem 1. Scheduling: 13 / 16** |        |        |        | **Problem 2. Race: 10 / 10** |        |        | **Problem 3. Queue: 10 / 12** |        |        | **Problem 4. Banker's: 10.5 / 12** |        |        |           |
|------------------------------------|--------|--------|--------|------------------------------|--------|--------|-------------------------------|--------|--------|------------------------------------|--------|--------|-----------|
| **1a**                             | **1b** | **1c** | **1d** | **2a**                       | **2b** | **2c** | **3a**                        | **3b** | **3c** | **4a**                             | **4b** | **4c** | **4d**    |
| **1 / 4**                          | 4 / 4  | 5 / 5  | 3 / 3  | 4 / 4                        | 3 / 3  | 3 / 3  | **1 / 3**                     | 6 / 6  | 3 / 3  | **2.5 / 3**                        | 4 / 4  | 3 / 3  | **1 / 2** |

| **Total before penalty: 43.5 / 50** | **Late penalty: none** | **Final mark: 43.5 / 50** |
|-------------------------------------|------------------------|---------------------------|

##### Where you lost points, and how to put it right

[TABLE]

##### Full credit for working on from your own figures: the true answers

| **1c**     | Your first three columns are right for the chart you drew. For the correct SRTF chart, turnaround is 11, 2, 2, 19, 8 (average **8.4**) and waiting is 3, 0, 1, 11, 3 (average **3.6**). |
|------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **1d**     | Your figures match your own charts. Under true SRTF P2 would start at 3 with no wait, so use your other figure: P4 waits until 16, against 9 in round robin.                            |
| **4b, 4c** | With P0's true Need (5,5,1) your sequence is still safe and P4's request is still refused. In 4c P0 is short of A by 2, not by 1.                                                       |

**What you did well.** In 1d you named the right measure for interactive users, response time, and then proved your point with start times read from your own two charts.

**Practice before the next assignment.** Redo 1a with a small table of the remaining time of every process at each arrival (t = 3, 4, 5, 8). Choose the smallest each time.

#### Candidate 4113

CSC 240 Operating Systems, Problem Set 2: marks and feedback. Received February 12, 5:05 p.m. On time.

| **Problem 1. Scheduling: 13 / 16** |        |           |           | **Problem 2. Race: 8 / 10** |        |           | **Problem 3. Queue: 11 / 12** |           |        | **Problem 4. Banker's: 10 / 12** |           |        |        |
|------------------------------------|--------|-----------|-----------|-----------------------------|--------|-----------|-------------------------------|-----------|--------|----------------------------------|-----------|--------|--------|
| **1a**                             | **1b** | **1c**    | **1d**    | **2a**                      | **2b** | **2c**    | **3a**                        | **3b**    | **3c** | **4a**                           | **4b**    | **4c** | **4d** |
| 4 / 4                              | 4 / 4  | **3 / 5** | **2 / 3** | **3 / 4**                   | 3 / 3  | **2 / 3** | 3 / 3                         | **5 / 6** | 3 / 3  | 3 / 3                            | **2 / 4** | 3 / 3  | 2 / 2  |

| **Total before penalty: 42 / 50** | **Late penalty: none** | **Final mark: 42 / 50** |
|-----------------------------------|------------------------|-------------------------|

##### Where you lost points, and how to put it right

[TABLE]

**What you did well.** In 4c you list, for each process left after P1, the resource that stops it: P0 and P2 (A), P3 (C), P4 (B). That is exactly how to show that no safe sequence exists.

**Practice before the next assignment.** Use that same check in every safe-sequence question. Write "Need \<= Work?" next to each process before you let it run, as you did in 4c but not in 4b.

#### Candidate 4118

CSC 240 Operating Systems, Problem Set 2: marks and feedback. Received February 12, 11:52 p.m. On time.

| **Problem 1. Scheduling: 9.5 / 16** |           |           |             | **Problem 2. Race: 2 / 10** |           |           | **Problem 3. Queue: 7 / 12** |           |           | **Problem 4. Banker's: 6 / 12** |           |           |           |
|-------------------------------------|-----------|-----------|-------------|-----------------------------|-----------|-----------|------------------------------|-----------|-----------|---------------------------------|-----------|-----------|-----------|
| **1a**                              | **1b**    | **1c**    | **1d**      | **2a**                      | **2b**    | **2c**    | **3a**                       | **3b**    | **3c**    | **4a**                          | **4b**    | **4c**    | **4d**    |
| **3 / 4**                           | **2 / 4** | **4 / 5** | **0.5 / 3** | **2 / 4**                   | **0 / 3** | **0 / 3** | **2 / 3**                    | **5 / 6** | **0 / 3** | 3 / 3                           | **2 / 4** | **1 / 3** | **0 / 2** |

| **Total before penalty: 24.5 / 50** | **Late penalty: none** | **Final mark: 24.5 / 50** |
|-------------------------------------|------------------------|---------------------------|

##### Where you lost points, and how to put it right

| **1a**  -1   | At t = 8 compare time **remaining**. P1 has run for 5 of its 8 ms, so it has 3 left, less than P5's 5. P1 runs on: P1 6-11, P5 11-16, P4 16-24.                                                                                                                                                                                            |
|--------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **1b**  -2   | The handout sets the quantum at 3 ms; you used 4. Your method is sound. With 3: P1 0-3, P2 3-5, P1 5-8, P3 8-9, P4 9-12, P5 12-15, P1 15-17, P4 17-20, P5 20-22, P4 22-24.                                                                                                                                                                 |
| **1c**  -1   | Your columns are right for your charts, but the averages are missing. From your own columns they are 8.8 and 4.0 for SRTF, 10.2 and 5.4 for RR (turnaround, then waiting). The handout also asks for completion times; leaving them out cost nothing here, but include them next time.                                                     |
| **1d**  -2.5 | Total turnaround is not what terminal users notice. Argue from response time (arrival to first run) or starvation, and give a figure. In your charts P4 waits 11 ms for its first turn under SRTF (5 to 16) and 6 ms under RR (5 to 11), so RR is the better choice. With a very large quantum nothing is interrupted and RR becomes FCFS. |
| **2a**  -2   | You have the two cases where one thread finishes first. If both load 5 before either stores, one update is lost and x is **8** (T1 stores last) or **10** (T2 stores last).                                                                                                                                                                |
| **2b**  -3   | You left this blank. One answer: T1 loads 5; T2 loads 5; T2 computes 10; T2 stores 10; T1 computes 8; T1 stores 8.                                                                                                                                                                                                                         |
| **2c**  -3   | r = x + 3 reads x before the lock, so both threads can still read 5. Put lock(m) before the load. Then **13 and 16** are both possible: the lock stops overlap but does not decide who goes first.                                                                                                                                         |
| **3a**  -1   | mutex must start at **1**. At 0, the first wait(mutex) sleeps forever and nothing can run.                                                                                                                                                                                                                                                 |
| **3b**  -1   | In the producer, in = (in + 1) % N must come before signal(mutex). Otherwise the other producer can read the old in and overwrite your job.                                                                                                                                                                                                |
| **3c**  -3   | This is a **deadlock**, and it happens when the buffer is full. The producer takes the mutex, then sleeps on wait(empty) still holding it. Only a consumer can signal empty, but it is stuck at wait(mutex).                                                                                                                               |
| **4b**  -2   | Your sequence is safe, but you must show Work after each process: (3,3,4), (5,4,6), (7,5,7), (9,5,10), (10,7,13).                                                                                                                                                                                                                          |
| **4c**  -2   | Passing both checks is only the start. Next write the provisional state: Available (3,1,1), P4 Allocation (1,3,5), P4 Need (3,4,1). Then test it for safety. P1 finishes, Work = (3,2,2), and no other process fits. It is unsafe, so **refuse**.                                                                                          |
| **4d**  -2   | They are different. Deadlock: a set of processes is blocked now, each waiting for something another one in the set holds. Unsafe: no finishing order can be guaranteed, but deadlock may never happen.                                                                                                                                     |

##### Credit given for working on from your own figures: the true answers

| **1c** | On the correct charts, turnaround and waiting average 8.4 and 3.6 for SRTF, 11.4 and 6.6 for RR. P1 to P5: SRTF turnaround 11, 2, 2, 19, 8, waiting 3, 0, 1, 11, 3; RR turnaround 17, 2, 5, 19, 14, waiting 9, 0, 4, 11, 9. |
|--------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

**What you did well.** Your consumer in 3b is completely right: it waits on full before mutex, moves out inside the mutex and signals empty at the end. Use it as the model for your producer.

**Practice before the next assignment.** Write out two-thread traces one instruction at a time. Start with 2b, then use the same method on the swapped producer in 3c.

**Come to the Learning Center.** Your total is below 60%, so you are invited to get help there: Mondays and Wednesdays, 4:30 to 6:00 p.m., Room 112. Bring this page and your script.

#### Candidate 4121

CSC 240 Operating Systems, Problem Set 2: marks and feedback. Attempt 2, received February 12, 8:47 p.m., is the one marked. On time.

| **Problem 1. Scheduling: 15 / 16** |        |        |        | **Problem 2. Race: 9 / 10** |           |        | **Problem 3. Queue: 11 / 12** |           |        | **Problem 4. Banker's: 10.5 / 12** |        |             |           |
|------------------------------------|--------|--------|--------|-----------------------------|-----------|--------|-------------------------------|-----------|--------|------------------------------------|--------|-------------|-----------|
| **1a**                             | **1b** | **1c** | **1d** | **2a**                      | **2b**    | **2c** | **3a**                        | **3b**    | **3c** | **4a**                             | **4b** | **4c**      | **4d**    |
| **3 / 4**                          | 4 / 4  | 5 / 5  | 3 / 3  | 4 / 4                       | **2 / 3** | 3 / 3  | 3 / 3                         | **5 / 6** | 3 / 3  | 3 / 3                              | 4 / 4  | **2.5 / 3** | **1 / 2** |

| **Total before penalty: 45.5 / 50** | **Late penalty: none** | **Final mark: 45.5 / 50** |
|-------------------------------------|------------------------|---------------------------|

##### Where you lost points, and how to put it right

[TABLE]

##### Full credit for working on from your own figures: the true answers

| **1c** | Your SRTF table is right for your own chart. With the correct chart P2 has completion 5, turnaround 2, waiting 0, and P3 has 6, 2, 1. The averages stay at 8.4 and 3.6. |
|--------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

**What you did well.** In 1b you wrote out the ready queue after every slice. It shows that you put new arrivals in the right place each time, and it makes the chart easy to check.

**Practice before the next assignment.** When you finish an answer, read your last line against the question. In 2b the final x is 10, not 8. In 3b, ask whether each signal names the thing that has just become available.

#### Candidate 4127

CSC 240 Operating Systems, Problem Set 2: marks and feedback. Received February 15, 10:48 p.m., before your extended deadline of 11:59 p.m. that day. On time.

| **Problem 1. Scheduling: 15.5 / 16** |        |        |             | **Problem 2. Race: 9 / 10** |        |        | **Problem 3. Queue: 12 / 12** |        |        | **Problem 4. Banker's: 12 / 12** |        |        |        |
|--------------------------------------|--------|--------|-------------|-----------------------------|--------|--------|-------------------------------|--------|--------|----------------------------------|--------|--------|--------|
| **1a**                               | **1b** | **1c** | **1d**      | **2a**                      | **2b** | **2c** | **3a**                        | **3b** | **3c** | **4a**                           | **4b** | **4c** | **4d** |
| 4 / 4                                | 4 / 4  | 5 / 5  | **2.5 / 3** | **3 / 4**                   | 3 / 3  | 3 / 3  | 3 / 3                         | 6 / 6  | 3 / 3  | 3 / 3                            | 4 / 4  | 3 / 3  | 2 / 2  |

| **Total before penalty: 48.5 / 50** | **Late penalty: none** | **Final mark: 48.5 / 50** |
|-------------------------------------|------------------------|---------------------------|

##### Where you lost points, and how to put it right

[TABLE]

**What you did well.** In 1d you worked out the response time of every process under both schedules, then compared the worst case (4 ms against 11 ms) as well as the mean. That is a strong way to support a design choice.

**Practice before the next assignment.** When you list possible outcomes, go through the cases one by one. For a race, take each thread in turn as the last to store, and write down the result for each.

#### Candidate 4130

CSC 240 Operating Systems, Problem Set 2: marks and feedback. Received February 13, 1:57 a.m.

| **Problem 1. Scheduling: 14.5 / 16** |           |             |        | **Problem 2. Race: 7 / 10** |           |           | **Problem 3. Queue: 11 / 12** |           |        | **Problem 4. Banker's: 11.5 / 12** |             |        |        |
|--------------------------------------|-----------|-------------|--------|-----------------------------|-----------|-----------|-------------------------------|-----------|--------|------------------------------------|-------------|--------|--------|
| **1a**                               | **1b**    | **1c**      | **1d** | **2a**                      | **2b**    | **2c**    | **3a**                        | **3b**    | **3c** | **4a**                             | **4b**      | **4c** | **4d** |
| 4 / 4                                | **3 / 4** | **4.5 / 5** | 3 / 3  | 4 / 4                       | **1 / 3** | **2 / 3** | 3 / 3                         | **5 / 6** | 3 / 3  | 3 / 3                              | **3.5 / 4** | 3 / 3  | 2 / 2  |

| **Total before penalty: 44 / 50** | **Late penalty: -5** | **Final mark: 39 / 50** |
|-----------------------------------|----------------------|-------------------------|

**Late penalty.** Your work came in 1 hour 58 minutes after the deadline, past the 15-minute grace period. That counts as one day, at 10% of the 50 points available: 5 points.

##### Where you lost points, and how to put it right

[TABLE]

##### Full credit for working on from your own figures: the true answers

| **1c** | The rest of your round robin table is right for your chart. With the correct chart P5 has completion 22, turnaround 14, waiting 9, and the averages are **11.4** and **6.6**. |
|--------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **1d** | You say P4 first runs at 12, which is right for your chart. On the correct chart it runs at 9, which makes your case stronger.                                                |

**What you did well.** In 4c you showed, for each of the four processes left after P1, which resource it needs and cannot get. That proves the state is unsafe.

**Practice before the next assignment.** When two threads touch the same variable, write the steps of each one in two columns and try to make them collide. Do this for 2b, then for your two producers in 3b.

#### Candidate 4134

CSC 240 Operating Systems, Problem Set 2: marks and feedback. Received February 13, 12:08 a.m., inside the 15-minute grace period. On time.

| **Problem 1. Scheduling: 14 / 16** |        |           |        | **Problem 2. Race: 8 / 10** |        |        | **Problem 3. Queue: 7 / 12** |           |           | **Problem 4. Banker's: 8 / 12** |           |           |           |
|------------------------------------|--------|-----------|--------|-----------------------------|--------|--------|------------------------------|-----------|-----------|---------------------------------|-----------|-----------|-----------|
| **1a**                             | **1b** | **1c**    | **1d** | **2a**                      | **2b** | **2c** | **3a**                       | **3b**    | **3c**    | **4a**                          | **4b**    | **4c**    | **4d**    |
| 4 / 4                              | 4 / 4  | **3 / 5** | 3 / 3  | **2 / 4**                   | 3 / 3  | 3 / 3  | 3 / 3                        | **2 / 6** | **2 / 3** | 3 / 3                           | **2 / 4** | **2 / 3** | **1 / 2** |

| **Total before penalty: 37 / 50** | **Late penalty: none** | **Final mark: 37 / 50** |
|-----------------------------------|------------------------|-------------------------|

##### Where you lost points, and how to put it right

[TABLE]

**What you did well.** In 2c you give both values and the real reason for them: either thread can be first to get the lock, and the order changes the answer.

**Practice before the next assignment.** Next to each semaphore, write what it counts. Then read wait(x) as "take one x" and signal(x) as "add one x", and rewrite 3b that way.

#### Candidate 4139

CSC 240 Operating Systems, Problem Set 2: marks and feedback. Received February 14, 4:20 p.m.

| **Problem 1. Scheduling: 15 / 16** |        |        |           | **Problem 2. Race: 10 / 10** |        |        | **Problem 3. Queue: 12 / 12** |        |        | **Problem 4. Banker's: 11.5 / 12** |        |        |        |
|------------------------------------|--------|--------|-----------|------------------------------|--------|--------|-------------------------------|--------|--------|------------------------------------|--------|--------|--------|
| **1a**                             | **1b** | **1c** | **1d**    | **2a**                       | **2b** | **2c** | **3a**                        | **3b** | **3c** | **4a**                             | **4b** | **4c** | **4d** |
| 4 / 4                              | 4 / 4  | 5 / 5  | **2 / 3** | 4 / 4                        | 3 / 3  | 3 / 3  | 3 / 3                         | 6 / 6  | 3 / 3  | **2.5 / 3**                        | 4 / 4  | 3 / 3  | 2 / 2  |

| **Total before penalty: 48.5 / 50** | **Late penalty: -10** | **Final mark: 38.5 / 50** |
|-------------------------------------|-----------------------|---------------------------|

**Late penalty.** Your work came in 1 day, 16 hours and 21 minutes after the deadline. That counts as two days, at 10% of the 50 points available for each: 10 points.

##### Where you lost points, and how to put it right

[TABLE]

##### Full credit for working on from your own figures: the true answers

| **4b** | Your sequence is safe for your own Need matrix. With the true Need (4,0,1), P2 cannot go first, because only 3 of A are free. A truly safe sequence is **P1, P3, P2, P0, P4**, with Work = (3,3,4), (5,4,6), (7,5,7), (9,5,10), (10,7,13).            |
|--------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **4c** | You ran every step correctly, but the true answer is the opposite: the request must be **refused**. After P1 finishes, Work is (3,2,2). P2 needs 4 of A, so it cannot run, and neither can P0 (A), P3 (C) or P4 (B). The provisional state is unsafe. |

**What you did well.** In 3b you put the buffer work into put() and get() and noted that they are called inside the mutex. The locking in your producer and consumer is easy to see and completely right.

**Practice before the next assignment.** Check a Need matrix before you use it: add Need to Allocation and see that you get Max back. One wrong entry here turned a refusal into a grant in 4c.

## PS2\_mark\_sheet.xlsx

[Open the file](output/PS2_mark_sheet.xlsx) · Excel workbook, 15 KB

**Sheet: Marks**

| Oakwood Apprentice College: mark sheet |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Course | CSC 240 Operating Systems |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Assignment | Problem Set 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Term | Spring 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Marked by | Daniel Kennedy |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date marked | February 17, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Candidate | 1a | 1b | 1c | 1d | 2a | 2b | 2c | 3a | 3b | 3c | 4a | 4b | 4c | 4d | Total before penalty |
| Max | 4 | 4 | 5 | 3 | 4 | 3 | 3 | 3 | 6 | 3 | 3 | 4 | 3 | 2 | 50 |
| 4102 | 4 | 4 | 4.5 | 3 | 4 | 3 | 2 | 3 | 6 | 3 | 3 | 4 | 3 | 2 | 48.5 |
| 4105 | 4 | 3 | 5 | 1 | 3 | 3 | 1 | 3 | 6 | 1 | 3 | 4 | 2 | 2 | 41 |
| 4109 | 1 | 4 | 5 | 3 | 4 | 3 | 3 | 1 | 6 | 3 | 2.5 | 4 | 3 | 1 | 43.5 |
| 4113 | 4 | 4 | 3 | 2 | 3 | 3 | 2 | 3 | 5 | 3 | 3 | 2 | 3 | 2 | 42 |
| 4118 | 3 | 2 | 4 | 0.5 | 2 | 0 | 0 | 2 | 5 | 0 | 3 | 2 | 1 | 0 | 24.5 |
| 4121 | 3 | 4 | 5 | 3 | 4 | 2 | 3 | 3 | 5 | 3 | 3 | 4 | 2.5 | 1 | 45.5 |
| 4127 | 4 | 4 | 5 | 2.5 | 3 | 3 | 3 | 3 | 6 | 3 | 3 | 4 | 3 | 2 | 48.5 |
| 4130 | 4 | 3 | 4.5 | 3 | 4 | 1 | 2 | 3 | 5 | 3 | 3 | 3.5 | 3 | 2 | 44 |
| 4134 | 4 | 4 | 3 | 3 | 2 | 3 | 3 | 3 | 2 | 2 | 3 | 2 | 2 | 1 | 37 |
| 4139 | 4 | 4 | 5 | 2 | 4 | 3 | 3 | 3 | 6 | 3 | 2.5 | 4 | 3 | 2 | 48.5 |

… (more columns in the original file)

**Sheet: Deductions**

| Candidate | Part | Points lost | Reason |
|---|---|---|---|
| 4102 | 1c | 0.5 | The average waiting time for round robin is given as 6.4, but the column (9, 0, 4, 11, 9) sums to 33 and averages 6.6. |
| 4102 | 2c | 1 | States the values 13 and 16 but gives no reason why both remain possible with the lock. |
| 4105 | 1b | 1 | At t = 3 P1 is put back in the queue ahead of P2, although the handout says a process arriving as a quantum ends goes ahead of the one whose quantum ended. |
| 4105 | 1d | 1 | The choice of SRTF is argued from average waiting and turnaround time only, not from response time or starvation. |
| 4105 | 1d | 1 | The figures quoted (3.6 against 6.6, 8.4 against 11.4) are averages and do not support an argument from response time or starvation. |
| 4105 | 2a | 1 | Leaves out 10, which is the result when both threads load 5 and T2 stores last. |
| 4105 | 2c | 1 | Gives 16 as the only value still possible, when 13 is possible too. |
| 4105 | 2c | 1 | The reason says T1 always gets the lock first, but a lock does not decide the order of the threads. |
| 4105 | 3c | 1 | Says the program still works, only slower, when in fact it deadlocks. |
| 4105 | 3c | 1 | Says a consumer will take a job out and wake the producer, when every consumer is blocked on the mutex the producer holds. |
| 4105 | 4c | 1 | Grants the request after the provisional state without running the safety algorithm on it. |
| 4109 | 1a | 3 | Draws non-preemptive SJF (P1 runs 0-8 without interruption) instead of shortest remaining time first, which the scheme marks at 1 in all. |
| 4109 | 3a | 1 | Starts empty at 0, when it should be 8 because all 8 slots are free at the start. |
| 4109 | 3a | 1 | Starts full at 8, when it should be 0 because there are no jobs at the start. |
| 4109 | 4a | 0.5 | The Need of P0 for A is given as 4, when it is 7 - 2 = 5. |
| 4109 | 4d | 1 | Explains an unsafe state but never says what a deadlocked state is. |
| 4113 | 1c | 2 | Computes waiting time as completion - burst instead of turnaround - burst, so the waiting column is wrong in both schedules. |
| 4113 | 1d | 1 | The choice rests on response time or starvation, but no figure from the charts or table is given to support it. |
| 4113 | 2a | 1 | Lists 5, which cannot occur because the last instruction to run is always a store of a changed value. |
| 4113 | 2c | 1 | The two threads lock different mutexes (m1 and m2), which do not exclude each other, so the point for one shared lock is lost. |
| 4113 | 3b | 1 | The consumer never calls signal(empty) after taking a job out. |
| 4113 | 4b | 2 | The sequence is not safe, because after P1 Work is (3,3,4) and P2 cannot run next as it needs 4 of A. |
| 4118 | 1a | 1 | At t = 8 P5 preempts P1 because its burst (5) is compared with P1's full burst (8) instead of the 3 ms P1 has left. |
| 4118 | 1b | 2 | Uses a quantum of 4 ms instead of 3 ms with round robin otherwise done properly, which the scheme marks at 2 in all. |
| 4118 | 1c | 1 | Average turnaround and average waiting time are missing for both schedules. |
| 4118 | 1d | 1 | The choice of SRTF is argued from total turnaround time only, not from response time or starvation. |
| 4118 | 1d | 1 | No figure from the charts or table is given to support an argument from response time or starvation. |
| 4118 | 1d | 0.5 | Does not say what happens to round robin when the quantum is very large (it becomes FCFS). |
| 4118 | 2a | 2 | Leaves out 8 and 10, the two values left when both threads load 5 and one update is lost. |
| 4118 | 2b | 3 | The part was left blank, so there is no interleaving to mark. |
| 4118 | 2c | 1 | The lock covers only the store, so both threads can still load x before either one has the lock. |
| 4118 | 2c | 1 | Gives 16 as the only value still possible, when 13 is possible too. |
| 4118 | 2c | 1 | Gives no reason that says what the lock does and does not control. |
| 4118 | 3a | 1 | Starts mutex at 0, when it should be 1 so that the first thread can enter. |
| 4118 | 3b | 1 | The producer updates in after signal(mutex), so the index update is outside the mutex. |
| 4118 | 3c | 1 | Calls the fault a race condition, when it is a deadlock. |
| 4118 | 3c | 1 | Does not say that the producer sleeps on the full buffer while it holds the mutex. |
| 4118 | 3c | 1 | Does not explain why no consumer can wake the producer. |
| 4118 | 4b | 2 | Gives a safe sequence but no Work vector after any step. |
| 4118 | 4c | 1 | Does not show the provisional state (Available, and the Allocation and Need of P4). |
| 4118 | 4c | 1 | Grants the request without running the safety algorithm. |
| 4118 | 4d | 1 | Does not say what a deadlock is. |
| 4118 | 4d | 1 | Says unsafe and deadlocked are the same, when an unsafe state need not lead to deadlock. |
| 4121 | 1a | 1 | At t = 4 P3 preempts P2 although both have 1 ms left, and the handout says the running process keeps the CPU in a tie. |
| 4121 | 2b | 1 | The trace is a valid lost update but T2 stores last, so it ends at 10 instead of 8. |
| 4121 | 3b | 1 | The consumer signals full instead of empty after taking a job out. |
| 4121 | 4c | 0.5 | The provisional Need of P4 is left at (3,5,3), when it should drop to (3,4,1). |
| 4121 | 4d | 1 | Says an unsafe state is certain to end in deadlock, when deadlock need not follow. |
| 4127 | 1d | 0.5 | Does not say what happens to round robin when the quantum is very large (it becomes FCFS). |
| 4127 | 2a | 1 | Leaves out 10, which is the result when both threads load 5 and T2 stores last. |
| 4130 | 1b | 1 | At t = 9 P5 runs before P4, although P4 joined the ready queue at t = 5 and P5 only at t = 8. |
| 4130 | 1c | 0.5 | The round robin waiting time of P5 is given as 5, but turnaround 11 - burst 5 is 6. |
| 4130 | 2b | 2 | Describes the lost update in words only, with no trace of the instructions. |
| 4130 | 2c | 1 | States the values 13 and 16 but gives no reason why both remain possible with the lock. |
| 4130 | 3b | 1 | The producer never takes the mutex, so its buffer access and index update are unprotected. |
| 4130 | 4b | 0.5 | After P2, the C entry of Work is given as 8, but 6 + 1 is 7. |
| 4134 | 1c | 2 | Computes waiting time as start - arrival, which is response time, instead of turnaround - burst, so the waiting column is wrong in both schedules. |
| 4134 | 2a | 2 | Leaves out 13 and 16, the two values left when one thread finishes before the other begins. |
| 4134 | 3b | 2 | The producer waits on full and signals empty, when it should wait on empty and signal full. |

… (7 more rows in the original file)
