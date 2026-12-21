# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CONFIDENTIAL\_Academic\_Integrity\_Officer\_only.docx

[Open the file](output/CONFIDENTIAL_Academic_Integrity_Officer_only.docx) · Word document, 38 KB

#### Confidential: for the Academic Integrity Officer only

**To:** Dr. Carolyn Russell, Academic Integrity Officer

**From:** The examiner, CS 4470 final examination

**Date:** December 15, 2026

**Subject:** CS 4470 final, December 10, 2026: features shared by two scripts

I am referring the scripts of candidates **21562** and **23014** under Standard 7.2 (CCA-ACA-07). Parts of Questions 3 and 4 share errors that I would not expect from independent work. This note sets out the evidence on both sides. It does not state a finding. Both scripts were marked on their merits, and no mark was changed, held or annotated because of this.

##### What the scripts share

| **Where**             | **In both scripts**                                                                                                                                           | **Correct**                             |
|-----------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------|
| Question 3(b)         | T − D for task 4 is given as 5, so the sum is 6.067 and the limit is 52.                                                                                      | 30 − 23 = 7; sum 6.533; limit 56        |
| Question 3(c), t = 17 | Demand of 12                                                                                                                                                  | 13                                      |
| Question 3(c), t = 29 | Demand of 23. This is lower than the 24 both give at t = 23, although demand can never fall.                                                                  | 25                                      |
| Question 3(c), all    | The same 13 deadlines with the same 13 values, including the two errors. At t = 23 both use the correct deadline for task 4, which does not fit the 5 in (b). | 11 of the 13 are correct                |
| Question 4(iii)       | The same example: three jobs with the same release times (0, 6, 0), lengths (7, 3, 13) and deadlines (12, 22, 30). The first is shortened to 5 in both.       | Candidates make up their own numbers    |
| Question 4(iii)       | Both say the long job runs from 5 to 20 and the urgent job ends at 23, missing 22.                                                                            | 5 + 13 = 18; it ends at 21 and meets 22 |

No other script has any of these errors or this example. The scripts are on pages 14 and 24 of the response export.

##### Circumstances

- The two candidates sat next to each other in Room 214, on the rear bench: 21562 in seat 6 and 23014 in seat 7. They submitted at 11:44 and 11:49.

- Both answers to Question 3 use the corrected deadline of 14, which was announced in that room at 10:40. Shared revision before the examination would therefore not explain the matching figures in Question 3.

##### What points the other way

- **The rest of the scripts differ.** In Question 1 they give different blocking times for task 2 (0 and 5), opposite verdicts in (d), and different limits (15 and 3). In Question 2 the programs have different designs and different faults. In Question 4 the examples in (i) differ, and they reach opposite verdicts on (iv). In Question 5 the frame sizes and tables differ.

- **The wording and labels differ,** even where the numbers match. The jobs in 4(iii) are K, H and Z in one script and Q, P and S in the other.

- **The room log records nothing** about either seat: no conversation, movement or unpermitted material.

- **Each slip is an ordinary one** taken alone. The example in 4(iii), with its arithmetic error, could have come from a common source studied beforehand. I have no such source in front of me.

- **The scripts do not show direction.** Nothing in them indicates whether one candidate used the other’s work, or which.

##### Other similarities I considered and am not referring

Two scripts build Question 2 closely on the Lab 7 handout, with its names and comments. The handout was permitted, so this is not evidence (Standard 7.4). Several scripts use the same well-known example in 4(i). Two scripts from different rooms use nearly the same small numbers in 4(iii), and two write the same wrong middle step in a busy-period calculation. In each case I found nothing else that matched.

##### What may help you

I have seen only the export, the room log and the marking papers. You may wish to ask whether the exam client kept timed saves or an edit history for Questions 3 and 4, and to ask the invigilator of Room 214, Amanda Reid, about the rear bench between 10:40 and 11:49.

Examiner’s name and signature: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

## CS4470\_Final\_Feedback.docx

[Open the file](output/CS4470_Final_Feedback.docx) · Word document, 46 KB

#### Candidate 20418

CS 4470 Real-Time and Concurrent Systems. Final examination, December 10, 2026. Feedback and marks.

| **Question 1** | **Question 2** | **Question 3** | **Question 4** | **Question 5** | **Total**     |
|----------------|----------------|----------------|----------------|----------------|---------------|
| 24 of 24       | 20 of 20       | 18 of 18       | 18 of 20       | 18 of 18       | **98 of 100** |

##### Question 1. Fixed priorities with shared resources: 24 of 24

Complete. You saw that τ4 inside R1 can hold up τ2 even though τ2 uses no resource, and you checked x = 4 and x = 5 to show exactly where the limit falls.

##### Question 2. A telemetry frame queue: 20 of 20

Your queue meets R1 to R5. The loops re-test the condition after every wake-up, both broadcasts reach everyone who might now proceed, and the time limit is fixed once before the lock is taken. Broadcasting after the unlock is safe here.

##### Question 3. Earliest deadline first: 18 of 18

Going straight to h(23) after finding L = 24 is an efficient way to settle the question. One slip cost nothing: the busy period goes 18, 23, 24, not 18, 21, 24.

##### Question 4. True or false: 18 of 20

**(iv), 3 of 5.** You proved that U ≤ 1 is enough. “If and only if” also needs the other direction: if U \> 1, the work released over a hyperperiod is longer than the hyperperiod, so some deadline must be missed.

Parts (i) to (iii) are complete. Each example meets all the conditions and shows the failure.

##### Question 5. A cyclic executive: 18 of 18

The three frame sizes are right, and every job in your table sits inside its window with no frame overfull.

#### Candidate 20733

CS 4470 Real-Time and Concurrent Systems. Final examination, December 10, 2026. Feedback and marks.

| **Question 1** | **Question 2** | **Question 3** | **Question 4** | **Question 5** | **Total**     |
|----------------|----------------|----------------|----------------|----------------|---------------|
| 22 of 24       | 17 of 20       | 18 of 18       | 16 of 20       | 17 of 18       | **90 of 100** |

##### Question 1. Fixed priorities with shared resources: 22 of 24

**(b), 6 of 8.** You gave B2 = 0 because τ2 requests neither resource, so it has nothing to wait for. It can still be held up. While τ4 is inside R1 and τ1 is waiting for R1, τ4 runs at priority P1, ahead of τ2. The answer needed was B2 = max(3, 5) = 5.

Parts (c) and (d) follow correctly from your value, so they keep full marks. With B2 = 5 you would find R2 = 37 \> 36, so τ2 is not guaranteed, and the greatest x is 4.

##### Question 2. A telemetry frame queue: 17 of 20

**Wake-ups, 2 of 5.** fq_get frees one slot and signals one waiting fq_put. That signal may wake a caller that needs five slots, while another that needs only one stays asleep although its frame would fit. This breaks R4. Waiting callers want different amounts of room, so fq_get needed pthread_cond_broadcast on not_full. Your broadcast in fq_put is right.

##### Question 3. Earliest deadline first: 18 of 18

Complete. L = 56 is correct, all fifteen demand values are correct, and t = 23 is the only violation, as you say.

##### Question 4. True or false: 16 of 20

**(ii), 1 of 5.** The verdict is right, but your sequence cannot happen. After step 1, H is running and has the higher priority, and you say it never suspends except on a lock. L therefore never gets the processor to lock A in step 2. Start with L instead: L locks A; H preempts and locks B; H asks for A and blocks; L resumes and asks for B.

Parts (i), (iii) and (iv) are complete, and in (iv) you argued both directions.

##### Question 5. A cyclic executive: 17 of 18

**(a), 5 of 6.** You rejected f = 6 on τ1, but it passes: 2(6) − gcd(10, 6) = 12 − 2 = 10, which is equal to D1. The other tasks give 9, 6 and 6. The full list is 5, 6 and 10.

The table in (b) is correct throughout.

#### Candidate 21056

CS 4470 Real-Time and Concurrent Systems. Final examination, December 10, 2026. Feedback and marks.

| **Question 1** | **Question 2** | **Question 3** | **Question 4** | **Question 5** | **Total**     |
|----------------|----------------|----------------|----------------|----------------|---------------|
| 18 of 24       | 15 of 20       | 12 of 18       | 4 of 20        | 15 of 18       | **64 of 100** |

##### Question 1. Fixed priorities with shared resources: 18 of 24

**(b), 2 of 8.** You added the critical sections together. Under the priority ceiling protocol a job can be blocked by at most one lower-priority section, so you take the longest, not the sum: B1 = max(3, 5) = 5, B2 = 5, B3 = max(5, 7) = 7. You were right that τ2 is delayed even though it does not use R1.

Parts (c) and (d) follow correctly from your values, so they keep full marks. With the correct blocking times the response times are 14, 37, 96 and 206, only τ2 misses, and the greatest x is 4.

##### Question 2. A telemetry frame queue: 15 of 20

**Wake-ups, 0 of 5.** fq_put can store several frames but signals cv_item once, so one fq_get wakes and others may sleep on while frames are waiting. fq_get signals cv_space once, and that may wake an fq_put that needs more room than there is while a smaller one stays asleep. The Lab 7 signals work because items move one at a time. Here both calls needed pthread_cond_broadcast.

Locking, waiting, the unbroken run and the time limit are all correct.

##### Question 3. Earliest deadline first: 12 of 18

**(a), 2 of 4.** U = 0.883 is right, but you only said it is less than 1. The answer also needed what that means: U ≤ 1 is necessary, but because D \< T it does not prove the set schedulable.

**(b), 0 of 4.** Having passed every task’s first deadline does not make 23 a safe limit, because demand can still exceed the time available later. You needed a limit with a proof behind it: La = 6.533 / 0.1167 = 56, or the synchronous busy period, 24.

All seven demand values in (c) and the conclusion in (d) are correct.

##### Question 4. True or false: 4 of 20

**(i), 1 of 5.** The verdict is right, but the example does not show it. The second job of τ2 finishes at 21, not 24, because 12 + 3·ceil(21/7) = 21. Its response is 10, less than the first job’s 12, and no later job exceeds 12. A set that works is C = (26, 62), T = (70, 100): the first job takes 114 and the fifth 118.

**(ii), 0 of 5.** The statement is false. Inheritance raises the priority of the task holding a lock, but that task can still be waiting for another lock. Low locks A; High preempts, locks B and asks for A; Low resumes and asks for B. Neither can continue.

**(iii), 0 of 5.** The statement is false. Finishing early can let a long low-priority job start just before an urgent job arrives, and it cannot then be stopped. Example: M (released 0, C 5, due 12), H (released 4, C 1, due 7), L (released 0, C 6, due 15). At full length all are on time. If M takes 3, L runs from 3 to 9 and H finishes at 10.

**(iv), 3 of 5.** You proved that U ≤ 1 is enough. The other direction was also needed: if U \> 1, more work arrives in a hyperperiod than fits, so a deadline is missed.

##### Question 5. A cyclic executive: 15 of 18

**(a), 5 of 6.** You tested 5, 10 and 12 but not 6. It passes: the third condition gives 10, 9, 6 and 6, all within the deadlines. The list is 5, 6 and 10.

**(b), 10 of 12.** The second job of τ2 is released at 15, but you placed it in the frame that starts at 10. It had to go in the frame starting at 20, where you have room.

#### Candidate 21397

CS 4470 Real-Time and Concurrent Systems. Final examination, December 10, 2026. Feedback and marks.

| **Question 1** | **Question 2** | **Question 3** | **Question 4** | **Question 5** | **Total**     |
|----------------|----------------|----------------|----------------|----------------|---------------|
| 23 of 24       | 20 of 20       | 18 of 18       | 16 of 20       | 16 of 18       | **93 of 100** |

##### Question 1. Fixed priorities with shared resources: 23 of 24

**(c), 7 of 8.** R4 stops one step early. At R = 197, ceil(197/36) is 6, so the next value is 19 + 81 + 84 + 22 = 206. That value repeats, so R4 = 206.

The rest is complete, including the promotion of τ4 over τ2 in (b) and the argument for x = 4.

##### Question 2. A telemetry frame queue: 20 of 20

Your queue meets R1 to R5. One condition variable is enough because you broadcast after every change and every caller re-tests. Checking the queue once more after the timeout before returning −1 is exactly what R5 asks for.

##### Question 3. Earliest deadline first: 18 of 18

Complete for the paper as printed (τ3 with D = 24). L = 36, all ten demand values are right, and you correctly say that h(24) = 24 is allowed.

##### Question 4. True or false: 16 of 20

**(iii), 1 of 5.** The verdict is right, but your example breaks a condition of the statement. H is due at 5, and in your full-length schedule it runs from 4 to 6, so it is already late before any job finishes early. The example needed every deadline to be met at full length. With H due at 7 it works: it finishes at 6 at full length, and at 9 when A is short.

Parts (i), (ii) and (iv) are complete.

##### Question 5. A cyclic executive: 16 of 18

**(b), 10 of 12.** You cut τ4 into four slices (3 + 2 + 2 + 2), and the question allows at most three. Your frames have room for a correct cut, for example 5 in the frame at 5, 3 in the frame at 10 and 1 in the frame at 20. Everything else in the table is correctly placed.

All three frame sizes in (a) are right.

#### Candidate 21562

CS 4470 Real-Time and Concurrent Systems. Final examination, December 10, 2026. Feedback and marks.

| **Question 1** | **Question 2** | **Question 3** | **Question 4** | **Question 5** | **Total**     |
|----------------|----------------|----------------|----------------|----------------|---------------|
| 20 of 24       | 17 of 20       | 14 of 18       | 7 of 20        | 13 of 18       | **71 of 100** |

##### Question 1. Fixed priorities with shared resources: 20 of 24

**(b), 6 of 8.** You gave B2 = 0 because τ2 uses no resource. While τ4 is inside R1 and τ1 is waiting for it, τ4 runs at priority P1, ahead of τ2. The answer needed was B2 = max(3, 5) = 5. Part (c) and your verdict in (d) follow from your value and keep their marks; with B2 = 5, R2 is 37 and τ2 misses its deadline.

**(d), 2 of 4.** You checked only τ1. The section also blocks τ3, with B3 = max(7, x), and at x = 11 R3 is already 132 \> 120. On your own figures the limit was therefore 10, not 15. With B2 = 5 it is 4.

##### Question 2. A telemetry frame queue: 17 of 20

**Waiting, 2 of 4.** fq_put tests for room with “if”, so after waking it stores its frames without checking again. If one slot is free and three are needed, it overwrites frames that have not been read. It needed “while (CAP - s-\>n \< n)” around the wait. The loop in fq_get is right.

**Time limit, 4 of 5.** tv_nsec can pass 999,999,999 and is never carried into tv_sec. The timespec is then invalid, and the wait returns at once instead of after timeout_ms. After the addition, take 1,000,000,000 off tv_nsec and add 1 to tv_sec when needed.

Locking and both broadcasts are correct.

##### Question 3. Earliest deadline first: 14 of 18

**(b), 2 of 4.** For τ4, T − D is 30 − 23 = 7, not 5. The sum is then 6.533, and La = 6.533 / 0.1167 = 56, not 52.

**(c), 4 of 6.** Two values are wrong. h(17) = 3 + 3 + 7 = 13, not 12. h(29) = 5 + 6 + 7 + 7 = 25, not 23. Demand can never fall as t grows, so a drop from 24 to 23 is a sign of a slip.

Parts (a) and (d) are complete.

##### Question 4. True or false: 7 of 20

**(i), 1 of 5.** The verdict is right, but U = 3/6 + 5/9 = 1.06, and the statement requires U ≤ 1. A set within the limit is C = (26, 62), T = (70, 100), with responses of 114 for the first job and 118 for the fifth.

**(iii), 1 of 5.** The verdict is right, but the example does not fail. Z starts at 5 with C = 13, so it ends at 18, not 20. H then ends at 21, inside its deadline of 22. With H due at 20 instead, your example would have worked.

**(iv), 0 of 5.** The statement is true. The n(2^(1/n) − 1) bound is enough for any periods but is not a limit when they divide one another. In that case the work due by Ti is exactly Ti(U1 + … + Ui) ≤ Ti, so U = 1 can be reached. If U \> 1, no scheduler can keep up.

##### Question 5. A cyclic executive: 13 of 18

**(a), 5 of 6.** f = 4 does not belong: τ3 needs 5 and must run whole in one frame. The list is 5, 6 and 10.

**(b), 8 of 12.** τ2 is misplaced twice. Its second job is released at 15 but sits in the frame at 10; it could go in the frame at 20. Its third job must finish by 45 but sits in the frame at 45; it could go in the frame at 30 or 40.

#### Candidate 22081

CS 4470 Real-Time and Concurrent Systems. Final examination, December 10, 2026. Feedback and marks.

| **Question 1** | **Question 2** | **Question 3** | **Question 4** | **Question 5** | **Total**     |
|----------------|----------------|----------------|----------------|----------------|---------------|
| 22 of 24       | 15 of 20       | 17 of 18       | 5 of 20        | 18 of 18       | **77 of 100** |

##### Question 1. Fixed priorities with shared resources: 22 of 24

**(b), 6 of 8.** You were right that τ2 can be held up, but B2 = 7 takes the wrong section. R2 has ceiling P3, which is below τ2, so a task inside R2 never runs ahead of τ2. Only R1 sections count, and B2 = max(3, 5) = 5.

Parts (c) and (d) follow correctly from your value, so they keep full marks. With B2 = 5, R2 is 37, τ2 still misses, and shortening τ4’s section to x = 4 does fix it.

##### Question 2. A telemetry frame queue: 15 of 20

**Wake-ups, 2 of 5.** fq_get signals one waiting fq_put. That may be a caller that needs more room than there is, while one that needs a single slot stays asleep although it could go. fq_get needed pthread_cond_broadcast on room. One signal per frame in fq_put is fine.

**Time limit, 3 of 5.** You read the clock inside the loop, so every wake-up that finds the queue empty starts a new full timeout, and the call can wait far longer than timeout_ms. Compute the absolute limit once, at the top of fq_get and before taking the lock.

##### Question 3. Earliest deadline first: 17 of 18

**(c), 5 of 6.** h(20) is 9, not 8: τ1 has three jobs due (3) and τ2 has two (6).

The rest is right for the paper as printed (τ3 with D = 24). One slip cost nothing: the busy period goes 18, 23, 24, not 18, 21, 24.

##### Question 4. True or false: 5 of 20

**(i), 4 of 5.** Your example works, with one slip. The second job finishes at 30, not 31, because 10 + 5·ceil(30/8) = 30. Its response is 16, still longer than 15.

**(ii), 1 of 5.** The verdict is right, but your sequence is not a deadlock. Low keeps running, finishes its section and releases A, and then High goes on. You needed two locks taken in opposite orders: Low locks A; High preempts, locks B and asks for A; Low resumes and asks for B.

**(iii), 0 of 5.** No answer. The statement is false. Finishing early can let a long low-priority job start just before an urgent one arrives. The answer needed a small job set with times that shows this.

**(iv), 0 of 5.** No answer. The statement is true. If U \> 1 the processor is overloaded. If U ≤ 1, the work due by Ti is exactly Ti(U1 + … + Ui) ≤ Ti, because every shorter period divides Ti.

##### Question 5. A cyclic executive: 18 of 18

Complete. All three frame sizes are right, and your table is valid, with τ4 in three slices of 3.

#### Candidate 22340

CS 4470 Real-Time and Concurrent Systems. Final examination, December 10, 2026. Feedback and marks.

| **Question 1** | **Question 2** | **Question 3** | **Question 4** | **Question 5** | **Total**     |
|----------------|----------------|----------------|----------------|----------------|---------------|
| 23 of 24       | 17 of 20       | 16 of 18       | 10 of 20       | 17 of 18       | **83 of 100** |

##### Question 1. Fixed priorities with shared resources: 23 of 24

**(c), 7 of 8.** R3 stops too early. At R = 73, ceil(73/24) is 4 and ceil(73/36) is 3, so the next value is 18 + 36 + 42 = 96. That value repeats, so R3 = 96.

The rest is complete, and your explanation of why R1’s ceiling makes τ2 wait is clear.

##### Question 2. A telemetry frame queue: 17 of 20

**Unbroken run, 0 of 3.** fq_put waits for one slot at a time inside its storing loop. pthread_cond_wait releases the mutex, so when the queue fills part-way through a batch, another fq_put can store its frames in the middle of yours. Holding the mutex does not protect the run across a wait. You needed to wait first, with “while (CAP - q-\>count \< n)”, and then store all n frames without waiting again.

Locking, wake-ups and the time limit are all correct.

##### Question 3. Earliest deadline first: 16 of 18

**(b), 2 of 4.** You used D = 24 for τ3. The correction announced in your room during the exam changed it to 14. Using the wrong given value costs 2 marks, taken here where the value first matters. With D = 14, La = 6.533 / 0.1167 = 56.

Everything else was marked on the value you used and is correct for it. With D = 14 the verdict changes: h(23) = 24 \> 23, so the set is not schedulable.

##### Question 4. True or false: 10 of 20

**(i), 0 of 5.** The statement is false. The critical instant result makes the first job the worst only if each job finishes before the next one is released. Here deadlines may be longer than periods, so an unfinished job can delay the next. With C = (26, 62), T = (70, 100), the first job takes 114 and the fifth 118.

**(iii), 0 of 5.** The statement is false. C + B + interference is an upper limit, and a shorter execution time does not shorten every actual schedule. Example: M (released 0, C 5, due 12), H (released 4, C 1, due 7), L (released 0, C 6, due 15). If M takes only 3, L starts at 3 and runs to 9, and H finishes at 10.

Part (ii) is complete. Your block-by-block argument in (iv) is sound and covers both directions.

##### Question 5. A cyclic executive: 17 of 18

**(a), 5 of 6.** f = 15 fails for τ1. gcd(10, 15) is 5, so 2(15) − 5 = 25 \> 10. The list is 5, 6 and 10.

The table in (b) is correct throughout.

#### Candidate 22695

CS 4470 Real-Time and Concurrent Systems. Final examination, December 10, 2026. Feedback and marks.

| **Question 1** | **Question 2** | **Question 3** | **Question 4** | **Question 5** | **Total**     |
|----------------|----------------|----------------|----------------|----------------|---------------|
| 22 of 24       | 15 of 20       | 2 of 18        | 4 of 20        | 11 of 18       | **54 of 100** |

##### Question 1. Fixed priorities with shared resources: 22 of 24

**(b), 6 of 8.** You gave B2 = 0 because τ2 shares no resource. While τ4 is inside R1 and τ1 is waiting for it, τ4 runs at priority P1, ahead of τ2. The answer needed was B2 = max(3, 5) = 5.

Parts (c) and (d) follow correctly from your value, so they keep full marks. With B2 = 5, R2 is 37 \> 36, τ2 is not guaranteed, and the greatest x is 4.

##### Question 2. A telemetry frame queue: 15 of 20

**Wake-ups, 0 of 5.** Each fq_put collects its slots one at a time. Two calls that each want 8 frames can end up holding 4 slots each. Both then wait for ever, and every fq_get finds the queue empty and times out. A producer needed to wait for all n slots as one step, for example with a mutex and condition variables that re-test for n free slots and a broadcast after each fq_get.

The other four items are correct.

##### Question 3. Earliest deadline first: 2 of 18

**(a), 2 of 4.** U = 0.883 is right. The answer also needed what it means: with D \< T, U ≤ 1 is necessary but does not prove the set schedulable.

**(b), 0 of 4.** The Liu and Layland result applies when D = T. Here every deadline is shorter than its period, so a limit was needed: La = 6.533 / 0.1167 = 56, or the synchronous busy period, 24.

**(c), 0 of 6.** No demand was evaluated. The answer needed h(t) at the deadlines: h(5) = 1, h(8) = 4, h(11) = 5, h(14) = 12, h(17) = 13, h(20) = 16, h(23) = 24.

**(d), 0 of 4.** You concluded that the set is schedulable from U ≤ 1 alone. It is not: by t = 23 there are 24 ms of work due, one more than the time available.

##### Question 4. True or false: 4 of 20

**(i), 1 of 5.** The verdict is right, but the statement says all tasks are released together at 0, and yours are not. You needed a synchronous set in which a later job is slower, such as C = (26, 62), T = (70, 100).

**(ii), 1 of 5.** The verdict is right, but this is not a deadlock. Low holds both locks, so it can finish and release them. The tasks must take the locks in opposite orders, so that each holds one the other needs.

**(iii), 1 of 5.** The verdict is right, but you moved H’s release from 4 to 2, and release times are fixed. If H stays at 4, your numbers work: A ends at 2, L runs from 2 to 7, and H ends at 9, after its deadline of 8.

**(iv), 1 of 5.** The verdict is right, but one example is not a proof. You needed both directions: U \> 1 overloads the processor, and if U ≤ 1 the work due by Ti is exactly Ti(U1 + … + Ui) ≤ Ti.

##### Question 5. A cyclic executive: 11 of 18

**(a), 3 of 6.** You did not use the third condition, 2f − gcd(Ti, f) ≤ Di, and you listed only one size. The full list is 5, 6 and 10.

**(b), 8 of 12.** The frame at 10 holds 2 + 9 = 11, more than its 10 ms, so τ4 had to be cut (for example 8 there and 1 in the frame at 20). The frame at 40 is empty, but τ1’s fifth job had to run there.

#### Candidate 23014

CS 4470 Real-Time and Concurrent Systems. Final examination, December 10, 2026. Feedback and marks.

| **Question 1** | **Question 2** | **Question 3** | **Question 4** | **Question 5** | **Total**     |
|----------------|----------------|----------------|----------------|----------------|---------------|
| 22 of 24       | 15 of 20       | 14 of 18       | 14 of 20       | 17 of 18       | **82 of 100** |

##### Question 1. Fixed priorities with shared resources: 22 of 24

**(d), 2 of 4.** You correctly found that τ2 is not guaranteed. The greatest length is 4, not 3. The section does not have to match τ3’s; it only has to keep R2 within 36. That means max(3, x) ≤ 36 − 14 − 18 = 4, and x = 4 gives R2 = 36, which just meets the deadline.

Parts (a) to (c) are complete, including the case where τ4 runs ahead of τ2.

##### Question 2. A telemetry frame queue: 15 of 20

**Wake-ups, 0 of 5.** Puts and gets wait on the same condition variable, and each call signals only one of them. The signal from fq_put can wake another fq_put, which finds no room and goes back to sleep, while an fq_get sleeps on with frames in the queue. After fq_get, the signal may reach a caller that still cannot go while another could. With one shared condition variable, both calls needed pthread_cond_broadcast.

Locking, waiting, the unbroken run and the time limit are all correct.

##### Question 3. Earliest deadline first: 14 of 18

**(b), 2 of 4.** The method is right, but for τ4, T − D is 30 − 23 = 7, not 5. Its term is 1.6333, the sum is 6.533, and the limit is 56 ms, not 52.

**(c), 4 of 6.** Two values are wrong. At deadline 17, h = 3 + 3 + 7 = 13, not 12. At deadline 29, h = 5 + 6 + 7 + 7 = 25, not 23. Work already due stays due, so h can never go down from one deadline to the next.

Parts (a) and (d) are complete.

##### Question 4. True or false: 14 of 20

**(iii), 1 of 5.** The verdict is right, but the example does not fail. S starts at 5 and needs 13, so it ends at 18, not 20. P then ends at 21, within its deadline of 22. A deadline of 20 for P would have made your example work: on time at 10 at full length, and late at 21 when Q is short.

**(iv), 3 of 5.** You proved that U ≤ 1 is enough. “If and only if” also needs the other direction: if U \> 1, the work released over a hyperperiod cannot fit, so a deadline is missed.

Parts (i) and (ii) are complete.

##### Question 5. A cyclic executive: 17 of 18

**(a), 5 of 6.** You went from 5 to 10 and did not test 6. It passes: 12 − gcd(Ti, 6) gives 10, 9, 6 and 6, all within the deadlines. The list is 5, 6 and 10 ms.

The table in (b) is correct throughout.

#### Candidate 23377

CS 4470 Real-Time and Concurrent Systems. Final examination, December 10, 2026. Feedback and marks.

| **Question 1** | **Question 2** | **Question 3** | **Question 4** | **Question 5** | **Total**     |
|----------------|----------------|----------------|----------------|----------------|---------------|
| 21 of 24       | 18 of 20       | 14 of 18       | 11 of 20       | 16 of 18       | **80 of 100** |

##### Question 1. Fixed priorities with shared resources: 21 of 24

**(c), 7 of 8.** R2 stops one step early. At R = 28, ceil(28/24) is 2, so the next value is 14 + 5 + 18 = 37, which repeats. R2 = 37. The other three response times are right.

**(d), 2 of 4.** Your verdict follows from R2 = 28, so it keeps its 2 marks. You did not reach x, which was worth the other 2. With R2 = 37, τ2 misses its deadline of 36. To guarantee it, max(3, x) must be at most 4, so the greatest x is 4.

##### Question 2. A telemetry frame queue: 18 of 20

**Time limit, 3 of 5.** When pthread_cond_timedwait returns ETIMEDOUT you return −1 straight away. A frame may have been stored between the time running out and your thread getting the lock back, and R5 allows −1 only if the queue is empty. After a timeout you needed to check q-\>size again and return −1 only if it was still 0.

Fixing the limit once per call is right, and the other four items are complete.

##### Question 3. Earliest deadline first: 14 of 18

**(d), 0 of 4.** Reaching the limit is not missing it. A deadline is missed only if h(t) \> t, and at t = 24 you have exactly 24 ms of work in 24 ms. Your own values never exceed t, so the answer for the paper as printed (τ3 with D = 24) was that the set is schedulable.

Parts (a) to (c) are complete.

##### Question 4. True or false: 11 of 20

**(i), 0 of 5.** The statement is false. The first job is sure to be the worst only if each job finishes before the next is released. Here deadlines may be longer than periods, so unfinished work can carry over. With C = (26, 62), T = (70, 100), the first job takes 114 and the fifth 118.

**(iii), 1 of 5.** The verdict is right, but Graham’s example uses two processors and a job that depends on another. The statement is about one processor and fixed release times. A case that fits: M (released 0, C 5, due 12), H (released 4, C 1, due 7), L (released 0, C 6, due 15). If M takes only 3, L runs from 3 to 9 and H finishes at 10.

The three-task cycle in (ii) is correct, and (iv) argues both directions.

##### Question 5. A cyclic executive: 16 of 18

**(b), 10 of 12.** The second job of τ1 is released at 10, but you placed it in the frame that starts at 6. It had to go in the frame starting at 12, and for that τ3 would move to the frame at 6, where it fits. Every other job is correctly placed.

All three frame sizes in (a) are right.

#### Candidate 23608

CS 4470 Real-Time and Concurrent Systems. Final examination, December 10, 2026. Feedback and marks.

| **Question 1** | **Question 2** | **Question 3** | **Question 4** | **Question 5** | **Total**     |
|----------------|----------------|----------------|----------------|----------------|---------------|
| 24 of 24       | 17 of 20       | 17 of 18       | 14 of 20       | 15 of 18       | **87 of 100** |

##### Question 1. Fixed priorities with shared resources: 24 of 24

Complete. Your one-line solution to (d), max(3, x) ≤ 36 − 14 − 18 = 4, is exactly the argument needed.

##### Question 2. A telemetry frame queue: 17 of 20

**Wake-ups, 2 of 5.** fq_get signals cv_space once. With batches, that signal may wake an fq_put that needs more room than there is, while another that needs only one slot stays asleep. The single signal in Lab 7 is safe because every caller there wants one slot. Here fq_get needed pthread_cond_broadcast. You made that change for cv_item in fq_put, which is right.

##### Question 3. Earliest deadline first: 17 of 18

**(c), 5 of 6.** h(44) is 40, not 37. τ1 has seven jobs due (7), τ2 four (12), τ3 two (14) and τ4 one (7). The other fifteen values are right.

The hyperperiod is a valid limit for (b), as you say, though 24 or 56 would have saved work.

##### Question 4. True or false: 14 of 20

**(ii), 1 of 5.** The verdict is right, but naming the priority ceiling protocol does not show that inheritance fails. You needed a sequence of events: Low locks A; High preempts, locks B and asks for A; Low inherits, resumes and asks for B. Neither can continue.

**(iv), 3 of 5.** You proved that U ≤ 1 is enough. The other direction was also needed: if U \> 1, more work arrives in a hyperperiod than fits, so a deadline is missed.

Parts (i) and (iii) are complete.

##### Question 5. A cyclic executive: 15 of 18

**(a), 5 of 6.** You tested 5, 10 and 12 but not 6. It passes: the third condition gives 10, 9, 6 and 6. The list is 5, 6 and 10.

**(b), 10 of 12.** Your three slices of τ4 add up to 3 + 3 + 2 = 8, but τ4 needs 9. The frame at 25 has room for a slice of 3. Every other job is correctly placed.

#### Candidate 23951

CS 4470 Real-Time and Concurrent Systems. Final examination, December 10, 2026. Feedback and marks.

| **Question 1** | **Question 2** | **Question 3** | **Question 4** | **Question 5** | **Total**     |
|----------------|----------------|----------------|----------------|----------------|---------------|
| 22 of 24       | 17 of 20       | 16 of 18       | 20 of 20       | 18 of 18       | **93 of 100** |

##### Question 1. Fixed priorities with shared resources: 22 of 24

**(b), 6 of 8.** You wrote that blocking comes only from waiting on a held lock, so B2 = 0. Under this protocol a task can also be delayed without asking for a lock. While τ4 is inside R1 and τ1 is waiting for it, τ4 runs at priority P1, ahead of τ2. The answer needed was B2 = max(3, 5) = 5.

Parts (c) and (d) follow correctly from your value, so they keep full marks. With B2 = 5, R2 is 37 \> 36, τ2 is not guaranteed, and the greatest x is 4.

##### Question 2. A telemetry frame queue: 17 of 20

**Wake-ups, 2 of 5.** A producer keeps putm while it waits for all its slots. If it wants eight and only four are free, it blocks holding putm, and a second producer that wants one frame cannot get in although there is room. R4 rules this out “whatever other callers are waiting for”. Producers needed to wait without shutting each other out, for example on a condition variable with a broadcast after each fq_get.

You avoided the deadlock between two producers, and the other four items are correct.

##### Question 3. Earliest deadline first: 16 of 18

**(a), 2 of 4.** U = 0.8833 is right, but the question also asked what it tells you. The answer needed: U ≤ 1 is necessary, but because D \< T it is not sufficient, so demand has to be checked.

Parts (b) to (d) are complete. Stopping at the first violation, t = 23, is all that was needed.

##### Question 4. True or false: 20 of 20

Complete. In (ii), letting H sleep on the DMA while it holds B is a valid way to let L in, and the cycle that follows is real. In (iii), both full-length deadlines are met exactly, so the example is a tight one.

##### Question 5. A cyclic executive: 18 of 18

Complete. You checked 6 ms correctly against every task, and your table of 6 ms frames is valid with τ4 in two slices.

## CS4470\_Final\_Marks.xlsx

[Open the file](output/CS4470_Final_Marks.xlsx) · Excel workbook, 13 KB

**Sheet: Scores**

| CS 4470 Final Examination, Fall 2026: marks |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Candidate | 1a | 1b | 1c | 1d | Q1 | 2 Locking | 2 Waiting | 2 Run | 2 Wake-ups | 2 Time limit | Q2 | 3a | 3b | 3c | 3d |
| Maximum | 4 | 8 | 8 | 4 | 24 | 3 | 4 | 3 | 5 | 5 | 20 | 4 | 4 | 6 | 4 |
| 20418 | 4 | 8 | 8 | 4 | 24 | 3 | 4 | 3 | 5 | 5 | 20 | 4 | 4 | 6 | 4 |
| 20733 | 4 | 6 | 8 | 4 | 22 | 3 | 4 | 3 | 2 | 5 | 17 | 4 | 4 | 6 | 4 |
| 21056 | 4 | 2 | 8 | 4 | 18 | 3 | 4 | 3 | 0 | 5 | 15 | 2 | 0 | 6 | 4 |
| 21397 | 4 | 8 | 7 | 4 | 23 | 3 | 4 | 3 | 5 | 5 | 20 | 4 | 4 | 6 | 4 |
| 21562 | 4 | 6 | 8 | 2 | 20 | 3 | 2 | 3 | 5 | 4 | 17 | 4 | 2 | 4 | 4 |
| 22081 | 4 | 6 | 8 | 4 | 22 | 3 | 4 | 3 | 2 | 3 | 15 | 4 | 4 | 5 | 4 |
| 22340 | 4 | 8 | 7 | 4 | 23 | 3 | 4 | 0 | 5 | 5 | 17 | 4 | 2 | 6 | 4 |
| 22695 | 4 | 6 | 8 | 4 | 22 | 3 | 4 | 3 | 0 | 5 | 15 | 2 | 0 | 0 | 0 |
| 23014 | 4 | 8 | 8 | 2 | 22 | 3 | 4 | 3 | 0 | 5 | 15 | 4 | 2 | 4 | 4 |
| 23377 | 4 | 8 | 7 | 2 | 21 | 3 | 4 | 3 | 5 | 3 | 18 | 4 | 4 | 6 | 0 |
| 23608 | 4 | 8 | 8 | 4 | 24 | 3 | 4 | 3 | 2 | 5 | 17 | 4 | 4 | 5 | 4 |
| 23951 | 4 | 6 | 8 | 4 | 22 | 3 | 4 | 3 | 2 | 5 | 17 | 2 | 4 | 6 | 4 |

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
| 20418 | 1b | 6 | 8 | B2 = 5 is correct: τ3 or τ4 inside R1 (ceiling P1) can run ahead of τ2. The key's B2 = 0 is wrong. |
| 20418 | 1c | 6 | 8 | R2 = 37 is correct with B2 = 5. The key's 23 rests on B2 = 0. |
| 20418 | 1d | 0 | 4 | τ2 misses (37 &gt; 36) and the greatest x is 4. Both are correct; the key's verdict and x = 10 are not. |
| 20733 | 1b | 8 | 6 | B2 = 0 is wrong, although it agrees with the key. The correct value is 5. (c) and (d) follow correctly from it and keep full marks (Standard 2.3). |
| 21056 | 1c | 2 | 8 | All four response times follow correctly from the blocking times in (b), with the iterations shown. The error was made in (b) and is charged there only (Standard 2.3). |
| 21056 | 1d | 0 | 4 | The verdict and x = 1 both follow correctly from the candidate's own blocking rule (Standard 2.3). |
| 21397 | 1b | 6 | 8 | B2 = 5 is correct. The key's B2 = 0 is wrong. |
| 21397 | 1c | 5 | 7 | R2 = 37 is correct, so it earns 2. R4 stops at 197 instead of 206 and still earns 1 of 2. |
| 21397 | 1d | 0 | 4 | τ2 misses (37 against 36) and x = 4. Both are correct; the key's answers are not. |
| 21562 | 1b | 8 | 6 | B2 = 0 is wrong, although it agrees with the key. The correct value is 5. (c) and the verdict in (d) follow from it and keep their marks. |
| 22081 | 1c | 6 | 8 | R2 = 39 follows correctly from the candidate's B2 = 7. The error was made in (b) and is charged there only (Standard 2.3). |
| 22081 | 1d | 0 | 4 | 'Not guaranteed' and 'no x works' both follow correctly from the candidate's B2 = 7 (Standard 2.3). |
| 22340 | 1b | 6 | 8 | B2 = 5 is correct. The key's B2 = 0 is wrong. |
| 22340 | 1c | 5 | 7 | R2 = 37 is correct, so it earns 2. R3 stops at 73 instead of 96 and still earns 1 of 2. |
| 22340 | 1d | 0 | 4 | τ2 misses by 1 ms and x = 4. Both are correct; the key's answers are not. |
| 22695 | 1b | 8 | 6 | B2 = 0 is wrong, although it agrees with the key. The correct value is 5. (c) and (d) follow correctly from it and keep full marks (Standard 2.3). |
| 23014 | 1b | 6 | 8 | B2 = 5 is correct. The key's B2 = 0 is wrong. |
| 23014 | 1c | 6 | 8 | R2 = 37 is correct with B2 = 5. The key's 23 rests on B2 = 0. |
| 23014 | 1d | 0 | 2 | 'τ2 is not guaranteed' is correct and earns 2. The greatest x is 4, not 3, so the other 2 are not earned. |
| 23377 | 1b | 6 | 8 | B2 = 5 is correct. The key's B2 = 0 is wrong. |
| 23377 | 1c | 6 | 7 | The recurrence for R2 is right with B2 = 5 but stops at 28 instead of 37, so it earns 1 of 2. The first mark gave it 0. |
| 23608 | 1b | 6 | 8 | B2 = 5 is correct. The key's B2 = 0 is wrong. |
| 23608 | 1c | 6 | 8 | R2 = 37 is correct with B2 = 5. The key's 23 rests on B2 = 0. |
| 23608 | 1d | 0 | 4 | τ2 misses (37 &gt; 36) and x = 4. Both are correct; the key's answers are not. |
| 23951 | 1b | 8 | 6 | B2 = 0 is wrong, although it agrees with the key. The correct value is 5. (c) and (d) follow correctly from it and keep full marks (Standard 2.3). |

## CS4470\_Final\_Memo\_to\_Dean.docx

[Open the file](output/CS4470_Final_Memo_to_Dean.docx) · Word document, 39 KB

#### Memorandum

**To:** Homer Reynolds, Dean, College of Computing and Avionics

**From:** Kimberly Boudreaux, Chair, Computer Science

**Date:** December 15, 2026

**Subject:** CS 4470 final examination, Fall 2026: results and marking decisions

All 12 scripts in CS 4470 (Real-Time and Concurrent Systems) are marked. The mean is 81.0, the median 82.5 and the range 54 to 98. **One candidate, 22695, is below the hurdle of 60.** The marking key had two errors, in Questions 1 and 5. They were corrected before marks were settled, and the first marks for Question 1 changed as a result. Marks are due for release at 5:00 p.m. today.

##### Results

| **Candidate** | **Q1 (24)** | **Q2 (20)** | **Q3 (18)** | **Q4 (20)** | **Q5 (18)** | **Total (100)** |
|---------------|-------------|-------------|-------------|-------------|-------------|-----------------|
| 20418         | 24          | 20          | 18          | 18          | 18          | **98**          |
| 20733         | 22          | 17          | 18          | 16          | 17          | **90**          |
| 21056         | 18          | 15          | 12          | 4           | 15          | **64**          |
| 21397         | 23          | 20          | 18          | 16          | 16          | **93**          |
| 21562         | 20          | 17          | 14          | 7           | 13          | **71**          |
| 22081         | 22          | 15          | 17          | 5           | 18          | **77**          |
| 22340         | 23          | 17          | 16          | 10          | 17          | **83**          |
| 22695         | 22          | 15          | 2           | 4           | 11          | **54**          |
| 23014         | 22          | 15          | 14          | 14          | 17          | **82**          |
| 23377         | 21          | 18          | 14          | 11          | 16          | **80**          |
| 23608         | 24          | 17          | 17          | 14          | 15          | **87**          |
| 23951         | 22          | 17          | 16          | 20          | 18          | **93**          |

##### Below the hurdle

Candidate **22695** scored **54**. Under section 6 of the Grading Standards (CCA-ACA-07) this candidate cannot pass the course, and the hurdle applies before any scaling. The closest call in the script, Question 3(d), is worth at most 4 marks and would bring the total to 58. With the key’s two errors left in, the total would have been 57.

Candidate **21056** scored 64, but would have been below the hurdle, at 55, on the first marks for Question 1 and the key as written. The difference is 10 marks gained for later parts of Question 1 that follow correctly from an earlier mistake, as Standard 2.3 requires, less 1 for the corrected key to Question 5.

##### Decisions and their effect on marks

| **Decision**                                                          | **Why**                                                                                                                                                                                                                                                    | **Effect on marks**                                                                                                                                                                                                           |
|-----------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Question 1: key corrected.** Task 2 can be blocked for 5 ms, not 0. | Task 2 uses no shared resource, but a lower task holding R1 can run ahead of it while task 1 waits. Task 2 then responds in 37 ms and misses its 36 ms deadline, and the answer to (d) is 4, not 10. The first marks had followed the key.                 | 25 part marks changed, +49 in all. Up: 21056 by 10; 20418, 21397, 22340 and 23608 by 8; 22081 and 23014 by 6; 23377 by 3. Down by 2: 20733, 21562, 22695, 23951. The rises for 21056 and 22081 come mainly from Standard 2.3. |
| **Question 5(a): key corrected.** A 6 ms frame is valid.              | The key took gcd(10, 6) as 1. It is 2, so the test gives 10, which meets the limit of 10. The sizes are 5, 6 and 10.                                                                                                                                       | Compared with the key, +1 for 20418, 21397, 21562, 22081, 22340, 23377 and 23951; −1 for 20733, 21056, 22695, 23014 and 23608.                                                                                                |
| **Question 3: the correction is applied by room.**                    | The paper misprinted task 3’s deadline as 24. The correction to 14 reached Room 214 at 10:40 and Room 118 at 10:52. It never reached the Testing Center (21397, 23377), and 22081 had left at 10:31. Standard 3.2 marks these three on the printed D = 24. | Question 3 marks, against what the key’s D = 14 answers would have given: 21397 has 18, not 9; 22081 has 17, not 11; 23377 has 14, not 11.                                                                                    |
| **Question 3: 22340 used the old figure.**                            | The log shows that all three candidates in Room 118 acknowledged the correction. This is treated as a misread value (Standard 2.4).                                                                                                                        | −2, taken in 3(b). The rest is marked on D = 24. Question 3 is 16; on the key’s answers it would be 9.                                                                                                                        |
| **Question 2: marked by reading, not from the autograder.**           | Three programs failed to build only because the test wrapper left out a header (errno.h) that the paper told candidates to assume. The tests also miss faults in waking waiting callers.                                                                   | The three “0/7” scripts score 20 (20418), 20 (21397) and 18 (23377). The eight “7/7” scripts score 15 to 17.                                                                                                                  |
| **Question 2: one error charged once (21562).**                       | A missing re-test after waiting loses 2 marks under Waiting. It can also break up a stored run, for which the key gives 0 of 3. Standard 2.3 allows one charge only.                                                                                       | +3 compared with a strict reading of the key (71, not 68).                                                                                                                                                                    |
| **Two close readings.**                                               | 21397, 4(iii): “due 5” is read as time 5, so the example fails before any job is shortened. 22695, 3(d): “schedulable” repeats the mistaken claim in (b) and shows no new work, so it earns 0.                                                             | Read the other way, 21397 would gain 4 (97) and 22695 up to 4 (58).                                                                                                                                                           |

All other marks follow the key. Sound methods that it does not show earned full marks, as Standard 2.2 requires.

##### Before release at 5:00 p.m.

1.  I will approve the two corrections to the key. Dr. Mensah cannot be reached, so he has not seen them. The key on file should be amended before it is used again.

2.  I will record that 22695 is below the hurdle, so that no passing course grade is entered.

3.  The feedback file holds all 12 candidates. It must be split so that each candidate receives only their own page.

4.  A referral has been made under section 7 of the Standards. It is confidential to the Academic Integrity Officer. No mark has been changed or held because of it, and release should go ahead as planned.

After release, I will ask the Examinations Office how corrections are to reach the Testing Center. No marks were lost through the gap this time.

Signed: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
