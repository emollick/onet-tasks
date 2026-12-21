# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FN-2027-08\_chargeback\_schedule\_draft5.pdf

[Open the file](inputs/FN-2027-08_chargeback_schedule_draft5.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
FN-2027-08 draft 5
Page 1
Supplier Chargeback Schedule, model year 2027
Thread Creek Controls, Grand Blanc, Michigan. Document FN-2027-08, draft 5, 30 November 2026. Owner:
Lorraine Banks, supplier finance. Planned effective date: 4 January 2027.
1. Purpose
1.1 When a system fails under cover we pay the claim and recover the cost from the suppliers of its parts.
This schedule sets the percentage each supplier carries.
1.2 Failed systems are scrapped in the field. We do not tear them down, so the cause of a particular claim is
not known. Cost for each system type is pooled for the year and split by the shares in this schedule.
2. Cover
2.1 A system is covered for its first 6,000 operating hours. Failures after 6,000 hours are at the owner’s cost
and are not charged to anyone.
2.2 Each system can have one claim. A replacement system is treated as a new unit.
3. Shares
3.1 A part’s share is the fraction of covered system failures that the part caused.
3.2 Shares for a system add to 100%.
3.3 The same rule is used for every system on the schedule.
3.4 The rule may use only mean lives that are already reported: the intact system, the system with the part
pulled, and the part on the single-part rig. Suppliers will not be asked for anything else.
3.5 Proposed rule: share = (mean life intact - mean life with the part pulled) / (rig mean life of the part), scaled
to add to 100% where needed. Wording to be confirmed after the KRI work.
4. Systems and expected cost
System
Name
Units shipping in 2027
Average claim ($)
TC-11
Steering assist sensing
41,200
412
TC-12
Cross-fed brake manifold
18,600
935
TC-13
Fan drive
52,750
268
TC-14
Accessory belt drive
36,400
351
TC-15
Dual coolant motors
22,900
574
TC-16
Dual control boards
27,300
688
TC-17
Off-road hydraulic assist
6,150
1,240
TC-18
Transfer case seal pack
14,800
797
Units are the September plan. Claim cost is the 2025 average including labor.
Appendix A. Finance split
A.1 Finance has used this rule since 2019 as a cross-check on engineering percentages.
A.2 Look at every group of parts. A group is worth 1 if those parts alone keep the system up and 0 if they do
not.

--- page 2 of 2 ---
FN-2027-08 draft 5
Page 2
A.3 The credit of a group is its worth less the credits of all the smaller groups inside it. Start with single parts
and work up. Credits can be negative.
A.4 Split the credit of each group among its own members in proportion to their reported failure rates (one
over rig mean life). Add up what each part gets. The totals add to 100%.
A.5 Example. Two parts, either of which keeps the system up. Reported rates are 1 and 2.
Group
Worth
Credit
To part 1
To part 2
Part 1
1
1
1.0000
0
Part 2
1
1
0
1.0000
Both
1
-1
-0.3333
-0.6667
Total
0.6667
0.3333
```

## RM-117\_four\_numbers.docx

[Open the file](inputs/RM-117_four_numbers.docx) · Word document, 38 KB

#### RM-117: Four numbers that keep matching

Thread Creek Controls, reliability group. Aaron Cox, 2 October 2026, revised 16 November 2026. To Omar Bell, Lorraine Banks and Jason Hughes.

##### 1. What we keep seeing

We started looking at this because three groups were each putting a percentage next to every part in a system, and nobody had compared them. Reliability counts which part took the system down. Finance splits credit across groups of parts. Design asks how much system life moves when a part gets worse. A fourth number came out of the pull tests on the bench. On every system we have tried, the four agree to within bench noise.

I think there is one principle underneath. This memo says what I think it is. Jason has drafted a proof of most of it (Draft 3, attached to the same request).

##### 2. The four numbers

**Caused share, C.** The fraction of systems in which the failure of this part is the event that takes the system down. Counted directly on the bench.

**Rate times drop, D.** The reported failure rate of the part, times the drop in mean system life when the part is pulled. The reported rate is one over the mean life of the part on the single-part rig. So D = (M intact - M pulled) / (rig mean life). “Pulled” means the part is dead at hour zero and the rest of the system is put on test as it stands.

**Finance split, F.** Lorraine’s rule, written out in Appendix A of the chargeback schedule.

**Sensitivity, s.** The percentage fall in mean system life for a one percent rise in the failure rate of the part, other parts unchanged. On the bench we raise the rate by ten percent and take s = -ln(M raised / M intact) / ln(1.1).

##### 3. What I think is true

**Claim 1.** C = D for every system. If the parts have steady rates it holds as it stands, and that includes parts that share load. If the parts wear out, the D values do not add to 100% as they come, but C = D once they are scaled to add to 100%.

**Claim 2.** C = F for every system.

**Claim 3.** C = s for every system with steady rates.

If all three hold then C, D, F and s are one number with four ways to measure it. D is by far the cheapest. It needs three mean lives and no teardown, so that is the one I would like to write into the schedule.

##### 4. Bench results

KRI Bench Lab ran these between June and August. Ten batches of 2,000 systems for each setup, all in bench_runs_2026.csv. Figures are percentages from the pooled batches. Standard error on C is about 0.35 points.

| System                                  | Part | C    | D    | D scaled to 100 | s       |
|-----------------------------------------|------|------|------|-----------------|---------|
| TC-01 Power feed, three parts in series | FU   | 31.8 | 32.1 | 32.0            | 32.6    |
|                                         | RL   | 47.9 | 48.2 | 48.1            | 49.2    |
|                                         | HN   | 20.3 | 20.0 | 19.9            | 21.4    |
| TC-02 Pressure sensing, two of three    | PA   | 33.2 | 33.8 | 33.8            | 33.3    |
|                                         | PB   | 33.1 | 33.0 | 32.9            | 33.4    |
|                                         | PC   | 33.7 | 33.3 | 33.3            | 33.5    |
| TC-03 Cross-fed manifold, prototype     | V1   | 17.6 | 17.3 | 17.5            | not run |
|                                         | V2   | 14.6 | 14.0 | 14.2            | not run |
|                                         | XV   | 3.7  | 3.9  | 4.0             | not run |
|                                         | V3   | 35.3 | 34.9 | 35.4            | not run |
|                                         | V4   | 28.9 | 28.5 | 28.9            | not run |
| TC-04 Twin pumps sharing load           | PU1  | 49.8 | 49.3 | 49.5            | 48.6    |
|                                         | PU2  | 50.2 | 50.2 | 50.5            | 48.7    |
| TC-05 Twin bearings, wear-out           | BG1  | 49.8 | 26.8 | 49.5            | not run |
|                                         | BG2  | 50.2 | 27.4 | 50.5            | not run |

Notes on the table. The three sensors in TC-02 are the same part number, and so are the two pumps in TC-04 and the two bearings in TC-05. TC-03 is the hardest layout and we did it with five different valves. The ten percent runs on TC-03 were dropped when the bench slot ran out. TC-05 was the only case that did not add to 100 before scaling (it came to 54).

The sum is the check I trust most. On TC-04 I expected trouble because the surviving pump works harder, and D still adds to 100.

##### 5. Systems on the schedule

TC-11 to TC-18 go on the 2027 schedule. None of them has been on the bench, but all the parts have fitted life models. Those are in schedule_systems_revC.xlsx with a blank table for the shares.

##### 6. Loose ends

- TC-16 has surges that can take out both boards in the same instant. We have been booking those to both boards.

- TC-17 parts are not independent across the fleet because hard-used vehicles are hard on everything. I do not know if that kills the result.

- I would like a version of this we can publish. The earlier submission came back, see the reviewer report.

## bench\_runs\_2026.csv

[Open the file](inputs/bench_runs_2026.csv) · CSV table, 26 KB

| run\_id | date | system | batch | seed | config | part | units | mean\_life\_h | caused\_counts | note |
|---|---|---|---|---|---|---|---|---|---|---|
| R4101 | 2026-06-08 | TC-01 | 1 | 29688 | intact |   | 2000 | 13347.4 | FU=620;RL=977;HN=403 |   |
| R4102 | 2026-06-08 | TC-01 | 1 | 29688 | pull | FU | 2000 | 0.0 |   | down at hour 0 |
| R4103 | 2026-06-08 | TC-01 | 1 | 29688 | pull | RL | 2000 | 0.0 |   | down at hour 0 |
| R4104 | 2026-06-08 | TC-01 | 1 | 29688 | pull | HN | 2000 | 0.0 |   | down at hour 0 |
| R4105 | 2026-06-08 | TC-01 | 1 | 29688 | rate+10% | FU | 2000 | 12947.8 |   | same seed as intact |
| R4106 | 2026-06-08 | TC-01 | 1 | 29688 | rate+10% | RL | 2000 | 12733.9 |   | same seed as intact |
| R4107 | 2026-06-08 | TC-01 | 1 | 29688 | rate+10% | HN | 2000 | 13069.4 |   | same seed as intact |
| R4108 | 2026-06-08 | TC-01 | 1 | 29688 | rig | FU | 2000 | 41925.8 |   |   |
| R4109 | 2026-06-08 | TC-01 | 1 | 29688 | rig | RL | 2000 | 27270.3 |   |   |
| R4110 | 2026-06-08 | TC-01 | 1 | 29688 | rig | HN | 2000 | 65285.9 |   |   |
| R4111 | 2026-06-09 | TC-01 | 2 | 65102 | intact |   | 2000 | 13256.4 | FU=646;RL=921;HN=433 |   |
| R4112 | 2026-06-09 | TC-01 | 2 | 65102 | pull | FU | 2000 | 0.0 |   | down at hour 0 |
| R4113 | 2026-06-09 | TC-01 | 2 | 65102 | pull | RL | 2000 | 0.0 |   | down at hour 0 |
| R4114 | 2026-06-09 | TC-01 | 2 | 65102 | pull | HN | 2000 | 0.0 |   | down at hour 0 |
| R4115 | 2026-06-09 | TC-01 | 2 | 65102 | rate+10% | FU | 2000 | 12844.8 |   | same seed as intact |
| R4116 | 2026-06-09 | TC-01 | 2 | 65102 | rate+10% | RL | 2000 | 12666.8 |   | same seed as intact |
| R4117 | 2026-06-09 | TC-01 | 2 | 65102 | rate+10% | HN | 2000 | 12986.5 |   | same seed as intact |
| R4118 | 2026-06-09 | TC-01 | 2 | 65102 | rig | FU | 2000 | 41411.9 |   |   |
| R4119 | 2026-06-09 | TC-01 | 2 | 65102 | rig | RL | 2000 | 28022.5 |   |   |
| R4120 | 2026-06-09 | TC-01 | 2 | 65102 | rig | HN | 2000 | 69524.2 |   |   |
| R4121 | 2026-06-10 | TC-01 | 3 | 91028 | intact |   | 2000 | 13976.4 | FU=647;RL=935;HN=418 |   |
| R4122 | 2026-06-10 | TC-01 | 3 | 91028 | pull | FU | 2000 | 0.0 |   | down at hour 0 |
| R4123 | 2026-06-10 | TC-01 | 3 | 91028 | pull | RL | 2000 | 0.0 |   | down at hour 0 |
| R4124 | 2026-06-10 | TC-01 | 3 | 91028 | pull | HN | 2000 | 0.0 |   | down at hour 0 |
| R4125 | 2026-06-10 | TC-01 | 3 | 91028 | rate+10% | FU | 2000 | 13532.6 |   | same seed as intact |
| R4126 | 2026-06-10 | TC-01 | 3 | 91028 | rate+10% | RL | 2000 | 13336.5 |   | same seed as intact |
| R4127 | 2026-06-10 | TC-01 | 3 | 91028 | rate+10% | HN | 2000 | 13694.6 |   | same seed as intact |
| R4128 | 2026-06-10 | TC-01 | 3 | 91028 | rig | FU | 2000 | 42096.8 |   |   |
| R4129 | 2026-06-10 | TC-01 | 3 | 91028 | rig | RL | 2000 | 27491.6 |   |   |
| R4130 | 2026-06-10 | TC-01 | 3 | 91028 | rig | HN | 2000 | 65797.2 |   |   |
| R4131 | 2026-06-11 | TC-01 | 4 | 94249 | intact |   | 2000 | 12794.3 | FU=637;RL=972;HN=391 |   |
| R4132 | 2026-06-11 | TC-01 | 4 | 94249 | pull | FU | 2000 | 0.0 |   | down at hour 0 |
| R4133 | 2026-06-11 | TC-01 | 4 | 94249 | pull | RL | 2000 | 0.0 |   | down at hour 0 |
| R4134 | 2026-06-11 | TC-01 | 4 | 94249 | pull | HN | 2000 | 0.0 |   | down at hour 0 |
| R4135 | 2026-06-11 | TC-01 | 4 | 94249 | rate+10% | FU | 2000 | 12411.0 |   | same seed as intact |
| R4136 | 2026-06-11 | TC-01 | 4 | 94249 | rate+10% | RL | 2000 | 12201.9 |   | same seed as intact |
| R4137 | 2026-06-11 | TC-01 | 4 | 94249 | rate+10% | HN | 2000 | 12546.6 |   | same seed as intact |
| R4138 | 2026-06-11 | TC-01 | 4 | 94249 | rig | FU | 2000 | 41692.7 |   |   |
| R4139 | 2026-06-11 | TC-01 | 4 | 94249 | rig | RL | 2000 | 28232.0 |   |   |
| R4140 | 2026-06-11 | TC-01 | 4 | 94249 | rig | HN | 2000 | 64761.0 |   |   |
| R4141 | 2026-06-12 | TC-01 | 5 | 35392 | intact |   | 2000 | 13440.5 | FU=667;RL=948;HN=385 |   |
| R4142 | 2026-06-12 | TC-01 | 5 | 35392 | pull | FU | 2000 | 0.0 |   | down at hour 0 |
| R4143 | 2026-06-12 | TC-01 | 5 | 35392 | pull | RL | 2000 | 0.0 |   | down at hour 0 |
| R4144 | 2026-06-12 | TC-01 | 5 | 35392 | pull | HN | 2000 | 0.0 |   | down at hour 0 |
| R4145 | 2026-06-12 | TC-01 | 5 | 35392 | rate+10% | FU | 2000 | 13009.8 |   | same seed as intact |
| R4146 | 2026-06-12 | TC-01 | 5 | 35392 | rate+10% | RL | 2000 | 12822.2 |   | same seed as intact |
| R4147 | 2026-06-12 | TC-01 | 5 | 35392 | rate+10% | HN | 2000 | 13189.4 |   | same seed as intact |
| R4148 | 2026-06-12 | TC-01 | 5 | 35392 | rig | FU | 2000 | 42118.8 |   |   |
| R4149 | 2026-06-12 | TC-01 | 5 | 35392 | rig | RL | 2000 | 27536.3 |   |   |
| R4150 | 2026-06-12 | TC-01 | 5 | 35392 | rig | HN | 2000 | 66948.8 |   |   |
| R4151 | 2026-06-15 | TC-01 | 6 | 99791 | intact |   | 2000 | 12666.9 | FU=663;RL=963;HN=374 |   |
| R4152 | 2026-06-15 | TC-01 | 6 | 99791 | pull | FU | 2000 | 0.0 |   | down at hour 0 |
| R4153 | 2026-06-15 | TC-01 | 6 | 99791 | pull | RL | 2000 | 0.0 |   | down at hour 0 |
| R4154 | 2026-06-15 | TC-01 | 6 | 99791 | pull | HN | 2000 | 0.0 |   | down at hour 0 |
| R4155 | 2026-06-15 | TC-01 | 6 | 99791 | rate+10% | FU | 2000 | 12270.0 |   | same seed as intact |
| R4156 | 2026-06-15 | TC-01 | 6 | 99791 | rate+10% | RL | 2000 | 12100.1 |   | same seed as intact |
| R4157 | 2026-06-15 | TC-01 | 6 | 99791 | rate+10% | HN | 2000 | 12422.1 |   | same seed as intact |
| R4158 | 2026-06-15 | TC-01 | 6 | 99791 | rig | FU | 2000 | 42189.8 |   |   |
| R4159 | 2026-06-15 | TC-01 | 6 | 99791 | rig | RL | 2000 | 27455.3 |   |   |

… (371 more rows in the original file)

## fwd\_pull\_test\_thread.eml

[Open the file](inputs/fwd_pull_test_thread.eml) · email, 3 KB

```
From: Elizabeth Rios <erios@kearsleyresearch.org>
To: Piotr Jimenez <pjimenez@kearsleyresearch.org>
Cc: Priya Dominguez <pdominguez@kearsleyresearch.org>
Date: Thu, 03 Dec 2026 14:22:08 -0500
Subject: Fwd: How we ran the Thread Creek pull tests

Piotr,

Priya said the Thread Creek job is landing with you. Here is the thread with their people about how the bench was set up. Read from the bottom.

One thing that is not in the thread. The "rate+10%" rows reuse the seeds from the intact batch with the same batch number, so the two means move together and the difference is much cleaner than the batch scatter would suggest.

Elizabeth Rios
Bench Lab, Kearsley Research Institute, Flint


---------- Forwarded message ----------
From: Elizabeth Rios
Date: Tue, Nov 24, 2026, 4:51 PM
To: Aaron Cox, Lorraine Banks, Jason Hughes

Aaron, yes to both.

Pulled means dead at hour zero and everything else live. On the twin pumps that means the pump that is left carries the whole load from the start, so it runs at its alone rate for its whole life. We did not jumper the load out. I would do TC-15 the same way if it ever comes to the bench.

Intact runs go until the system is down. There is no cut-off. The longest TC-03 unit ran past 98,000 hours.

Elizabeth


From: Lorraine Banks
Date: Tue, Nov 24, 2026, 3:37 PM
To: Aaron Cox, Elizabeth Rios, Jason Hughes

For the surges on the dual boards, please leave it the way we have it. If a surge takes both boards out together and that puts the system down, we book it to board A and to board B. Both suppliers know about the surges. I do need the column to add to 100 though, or the auditors send it back. Scale it if you have to.

I do not need to know which part failed in any one unit, only the split. We have about 220,000 units going out next year, so a couple of points on a line is real money to a supplier.

Lorraine


From: Aaron Cox
Date: Tue, Nov 24, 2026, 2:58 PM
To: Elizabeth Rios, Lorraine Banks, Jason Hughes

Two quick checks before this goes to KRI's math group.

Elizabeth, when you pull a pump on TC-04, does the other one see full load or shared load? And did the intact runs stop at any fixed hour?

Lorraine, how do you want surges booked on TC-16?

For TC-17 the duty factor is set by who buys the vehicle. One number per vehicle, same for the pump and both hoses, and it does not change over the life of the vehicle. We have no way to know it for a given unit.

Aaron


From: Jason Hughes
Date: Mon, Nov 23, 2026, 9:14 AM
To: Aaron Cox

The sum comes out to 100 on the pumps, give or take the usual scatter, batch after batch. I think that settles load sharing.

Jason
```

## hughes\_proof\_draft3.pdf

[Open the file](inputs/hughes_proof_draft3.pdf) · PDF, 269 KB

```
--- page 1 of 2 ---
1
Rate times drop equals caused share
Jason Hughes, Thread Creek Controls
Draft 3, 11 November 2026 (with RM-117)
1. Setup
A system has parts N = {1,…,n}. For a set A ⊆ N of parts that are up, φ(A) = 1 if the system is up and φ(A)
= 0 if it is down. Losing a part never helps: A ⊆ B implies φ(A) ≤ φ(B). Also φ(N) = 1 and φ(∅) = 0.
Failed parts stay failed.
Parts fail one at a time at random. Write ri for the failure rate of part i and R for the total rate of the parts
still up. Rates are always read in the current state, so a survivor that picks up load simply has a bigger ri.
M(A) is the mean time from now until the system goes down when the parts up now are exactly A. So
M(N) is the mean life of a new system, and M(N∖i) is its mean life with part i pulled. Ci(A) is the chance
that the failure which takes the system down is the failure of part i. If the system is already down, M(A) =
0 and Ci(A) = 0.
We want to show Ci = Di, where
2. The sum rule
Proposition 1. If the system is up with A up, then ∑i ∈ A Di(A) = 1.
Proof. The wait to the next failure has mean 1/R, and that failure is part i with chance ri/R. So
(1)
Since R = ∑i ∈ A ri, moving the sum to the left gives the claim. □
This is the 100% check we run on the bench.
3. The main result
Proposition 2. For every system, every part i and every state A with i ∈ A, Ci(A) = Di(A).
Proof. Condition on the next failure. It is part i with chance ri/R, and then part i is the cause exactly when
φ(A)−φ(A∖i) = 1. Otherwise some j ≠ i fails and we start again from A∖j. So
(2)
Equation (1) can be written for up and down states together as
(3)
Use (3) with part i pulled, and add riM(A∖i) to both sides:

--- page 2 of 2 ---
2
(4)
Subtract (4) from (3). The j = i term cancels, leaving
(5)
Multiply by ri:
(6)
Equations (2) and (6) are the same recursion and both start from zero in down states. By induction on the
number of parts up, Ci(A) = Di(A). □
Remark. Nothing above used the size of the rates or what they depend on, only which parts are up. The
proof covers load sharing word for word, and TC-04 agrees.
4. Parts that wear out
Corollary 3. If part i has mean life μi, put ri = 1/μi. Then after rescaling the Di to add to 100%, Di = Ci.
Proof. A part with mean life μi fails on average once every μi hours, so 1/μi is its average rate and
Proposition 2 applies on average. The raw Di do not add to 100% because the rate is not steady over the
life. Rescaling removes this. TC-05 agrees. □
5. Sensitivity
Let si be the percentage fall in M(N) for a one percent rise in ri, that is 
.
Proposition 4. si = Ci.
Proof. Doubling every rate halves M, so M is homogeneous of degree −1 in the rates and Euler's theorem
gives ∑isi = 1. Each si is at least zero, is zero for a part that does not matter, and does not change if all the
rates are scaled together. Ci has the same properties. For a series system both are ri/R. Every system is
built up from its series blocks by adding and subtracting, so two sets of shares that agree on series blocks
agree everywhere. TC-01, TC-02 and TC-04 agree. □
6. Still to write
•
The finance split. Lorraine's rule shares out each block in proportion to the ri, and it comes out the
same as Ci every time we have tried it. I have not written a proof.
•
Surges that take out two boards together.
•
A better title.
```

## hughes\_proof\_draft3.tex

[Open the file](inputs/hughes_proof_draft3.tex) · LaTeX, 5 KB

```
\documentclass[11pt]{article}
\usepackage{amsmath,amssymb}
\usepackage[margin=1in]{geometry}
\title{Rate times drop equals caused share}
\author{Jason Hughes, Thread Creek Controls}
\date{Draft 3, 11 November 2026 (with RM-117)}
\begin{document}
\maketitle


\section{Setup}

A system has parts $N=\{1,\dots,n\}$. For a set $A\subseteq N$ of parts that are up, $\varphi(A)=1$ if the system is up and $\varphi(A)=0$ if it is down. Losing a part never helps: $A\subseteq B$ implies $\varphi(A)\le\varphi(B)$. Also $\varphi(N)=1$ and $\varphi(\emptyset)=0$. Failed parts stay failed.

Parts fail one at a time at random. Write $r_i$ for the failure rate of part $i$ and $R$ for the total rate of the parts still up. Rates are always read in the current state, so a survivor that picks up load simply has a bigger $r_i$.

$M(A)$ is the mean time from now until the system goes down when the parts up now are exactly $A$. So $M(N)$ is the mean life of a new system, and $M(N\setminus i)$ is its mean life with part $i$ pulled. $C_i(A)$ is the chance that the failure which takes the system down is the failure of part $i$. If the system is already down, $M(A)=0$ and $C_i(A)=0$.

We want to show $C_i = D_i$, where
\[D_i(A)=r_i\,\bigl[M(A)-M(A\setminus i)\bigr].\]

\section{The sum rule}

\textbf{Proposition 1.} If the system is up with $A$ up, then $\sum_{i\in A} D_i(A)=1$.

\emph{Proof.} The wait to the next failure has mean $1/R$, and that failure is part $i$ with chance $r_i/R$. So
\[R\,M(A)=1+\sum_{i\in A} r_i\,M(A\setminus i).\tag{1}\]
Since $R=\sum_{i\in A} r_i$, moving the sum to the left gives the claim. $\square$

This is the 100\% check we run on the bench.

\section{The main result}

\textbf{Proposition 2.} For every system, every part $i$ and every state $A$ with $i \in A$, $C_i(A)=D_i(A)$.

\emph{Proof.} Condition on the next failure. It is part $i$ with chance $r_i/R$, and then part $i$ is the cause exactly when $\varphi(A)-\varphi(A\setminus i)=1$. Otherwise some $j\ne i$ fails and we start again from $A\setminus j$. So
\[R\,C_i(A)=r_i\bigl[\varphi(A)-\varphi(A\setminus i)\bigr]+\sum_{j\in A,\,j\neq i} r_j\,C_i(A\setminus j).\tag{2}\]

Equation (1) can be written for up and down states together as
\[R\,M(A)=\varphi(A)+\sum_{j\in A} r_j\,M(A\setminus j).\tag{3}\]

Use (3) with part $i$ pulled, and add $r_i M(A\setminus i)$ to both sides:
\[R\,M(A\setminus i)=\varphi(A\setminus i)+r_i\,M(A\setminus i)+\sum_{j\in A,\,j\neq i} r_j\,M(A\setminus\{i,j\}).\tag{4}\]

Subtract (4) from (3). The $j=i$ term cancels, leaving
\[R\,\bigl[M(A)-M(A\setminus i)\bigr]=\varphi(A)-\varphi(A\setminus i)+\sum_{j\in A,\,j\neq i} r_j\bigl[M(A\setminus j)-M(A\setminus\{i,j\})\bigr].\tag{5}\]

Multiply by $r_i$:
\[R\,D_i(A)=r_i\bigl[\varphi(A)-\varphi(A\setminus i)\bigr]+\sum_{j\in A,\,j\neq i} r_j\,D_i(A\setminus j).\tag{6}\]

Equations (2) and (6) are the same recursion and both start from zero in down states. By induction on the number of parts up, $C_i(A)=D_i(A)$. $\square$

\textbf{Remark.} Nothing above used the size of the rates or what they depend on, only which parts are up. The proof covers load sharing word for word, and TC-04 agrees.

\section{Parts that wear out}

\textbf{Corollary 3.} If part $i$ has mean life $\mu_i$, put $r_i=1/\mu_i$. Then after rescaling the $D_i$ to add to 100\%, $D_i=C_i$.

\emph{Proof.} A part with mean life $\mu_i$ fails on average once every $\mu_i$ hours, so $1/\mu_i$ is its average rate and Proposition 2 applies on average. The raw $D_i$ do not add to 100\% because the rate is not steady over the life. Rescaling removes this. TC-05 agrees. $\square$

\section{Sensitivity}

Let $s_i$ be the percentage fall in $M(N)$ for a one percent rise in $r_i$, that is $s_i=-\dfrac{r_i}{M}\dfrac{\partial M}{\partial r_i}$.

\textbf{Proposition 4.} $s_i=C_i$.

\emph{Proof.} Doubling every rate halves $M$, so $M$ is homogeneous of degree $-1$ in the rates and Euler's theorem gives $\sum_i s_i=1$. Each $s_i$ is at least zero, is zero for a part that does not matter, and does not change if all the rates are scaled together. $C_i$ has the same properties. For a series system both are $r_i/R$. Every system is built up from its series blocks by adding and subtracting, so two sets of shares that agree on series blocks agree everywhere. TC-01, TC-02 and TC-04 agree. $\square$

\section{Still to write}

\begin{itemize}
\item The finance split. Lorraine's rule shares out each block in proportion to the $r_i$, and it comes out the same as $C_i$ every time we have tried it. I have not written a proof.
\item Surges that take out two boards together.
\item A better title.
\end{itemize}
\end{document}
```

## reviewer\_report\_GLJ-2281.txt

[Open the file](inputs/reviewer_report_GLJ-2281.txt) · text, 2 KB

```
GREAT LAKES JOURNAL OF RELIABILITY MATHEMATICS
Manuscript GLJ-2281, "Rate times drop equals caused share" (Cox and Hughes)
Decision: reject, resubmission as a new paper welcome
Associate editor: Tunde Carlson
Date: 28 October 2026

Dear Mr. Cox,

One reviewer reported. I agree with the report and have nothing to add except
the practical points at the end.

REVIEWER 1

1. The paper reports that several importance percentages agree on a handful of
   examples. If there is a theorem here I would like to see it. At present the
   hypotheses are never stated in one place, and the text moves between "for our
   systems" and "for every system" without warning.

2. I have not checked the argument line by line.

3. A condition under which the identity holds is worth one page. A condition
   that is also necessary is worth a paper. If the authors believe the identity
   is special to some class of lifetimes, they should prove that nothing outside
   the class will do, and say exactly what "for every system" ranges over.

4. Where the identity fails, what is true instead? A reader will want a formula
   that reduces to the stated one in the good case.

5. There is no reference list. Reliability has had half a century to think about
   which component causes a failure, and other fields have thought about sharing
   credit for longer than that. The authors must say which parts of this are
   known, under what names, and what is left that is new.

6. Every example where two quantities are said to differ, or to agree, should be
   small enough to check by hand.

NOTES FROM THE EDITOR

Length is at most 12 pages including references. Letter size, 11 point.
Number theorems and displayed equations. Proofs go in the text, not in a
supplement. PDF for review, with an editable source (.docx or .tex).
We publish corrections to our own authors' drafts cheerfully, so please do not
be shy about saying that an earlier version was wrong.

Tunde Carlson
Associate editor
```

## schedule\_systems\_revC.xlsx

[Open the file](inputs/schedule_systems_revC.xlsx) · Excel workbook, 53 KB

**Sheet: Read me**

| Item | Note |
|---|---|
| File | Schedule systems for the 2027 supplier chargeback |
| Prepared by | Aaron Cox, reliability group, Thread Creek Controls |
| Revision | C, 2 December 2026 |
| Systems | One row per system. A system is up while every part in at least one listed path is up. |
| Parts | One row per part, with the fitted life model. Rates are failures per 100,000 operating hours. Weibull survival is exp(-(t/scale)^shape), t in hours. |
| Rig mean life | Mean life of the part tested on its own on the single-part rig, in hours. The failure rate we report for a part is one over this number. |
| Table | One row per part for the schedule. Columns D to F are blank, as fractions to four places. Add rows or columns if you need them. |
| Part lives | Failed parts are never repaired. All parts start new at hour zero. |

**Sheet: Systems**

| System | Name | What it needs | Paths | How the parts behave together |
|---|---|---|---|---|
| TC-11 | Steering assist sensing | Controller and any two of three sensors | (K + S1 + S2) or (K + S1 + S3) or (K + S2 + S3) | Parts fail independently. Steady rates. |
| TC-12 | Cross-fed brake manifold | Two lines with a cross-over valve that passes flow either way | (V1 + V3) or (V2 + V4) or (V1 + X + V4) or (V2 + X + V3) | Parts fail independently. Steady rates. |
| TC-13 | Fan drive | Motor and either fan | (M + F1) or (M + F2) | Parts fail independently. All three wear out. |
| TC-14 | Accessory belt drive | Clutch, then either the tensioner path or the bearing path | (EC + TN) or (EC + BR) | Parts fail independently. Clutch is steady, the other two wear out. |
| TC-15 | Dual coolant motors | Valve and either motor | (V + MA) or (V + MB) | Motors share load. When one motor is down the other runs at its alone rate from that moment. Valve rate never changes. |
| TC-16 | Dual control boards | Connector and either board | (C + BA) or (C + BB) | Each board and the connector fail on their own at the rates shown. On top of that a supply surge arrives at 1.2 per 100,000 h and kills both boards at once. It does not touch the connector. |
| TC-17 | Off-road hydraulic assist | Pump and either hose | (P + H1) or (P + H2) | Each vehicle has one duty factor Z that multiplies all three rates for life. Z is gamma with shape 3 and mean 1 across the fleet. Given Z the parts fail independently. |
| TC-18 | Transfer case seal pack | Housing and either the timed seal or the backup | (HG + SL) or (HG + BU) | Parts fail independently. The timed seal is consumed at a time spread evenly between 0 and 9,000 h. None last past 9,000 h. |

**Sheet: Parts**

| System | Part | Description | Supplier | Part number | Life model | Rate per 100,000 h | Weibull shape | Weibull scale (h) | Rig mean life (h) | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| TC-11 | K | Controller | Tri-City Electronics | TE-40117-B | Steady rate | 1.6 |   |   | 62500 |   |
| TC-11 | S1 | Torque sensor | Owosso Sensing | OS-2207 | Steady rate | 4 |   |   | 25000 |   |
| TC-11 | S2 | Angle sensor | Owosso Sensing | OS-2219-A | Steady rate | 6.5 |   |   | 15385 |   |
| TC-11 | S3 | Rack position sensor | Lapeer Instrument | LI-883 | Steady rate | 9 |   |   | 11111 |   |
| TC-12 | V1 | Primary inlet valve | Montrose Valve | MV-310 | Steady rate | 3.1 |   |   | 32258 |   |
| TC-12 | V2 | Secondary inlet valve | Montrose Valve | MV-312 | Steady rate | 4.7 |   |   | 21277 |   |
| TC-12 | X | Cross-over valve | Durand Fluid Parts | DF-0905 | Steady rate | 2.2 |   |   | 45455 |   |
| TC-12 | V3 | Primary outlet valve | Montrose Valve | MV-330 | Steady rate | 5.6 |   |   | 17857 |   |
| TC-12 | V4 | Secondary outlet valve | Durand Fluid Parts | DF-0921-R2 | Steady rate | 8 |   |   | 12500 |   |
| TC-13 | M | Drive motor | Lapeer Motor Products | LM-6120 | Weibull |   | 2.4 | 30000 | 26594 |   |
| TC-13 | F1 | Fan, low side | Clio Air Moving | CA-14 | Weibull |   | 2.4 | 14000 | 12411 |   |
| TC-13 | F2 | Fan, high side | Clio Air Moving | CA-20 | Weibull |   | 2.4 | 20000 | 17730 |   |
| TC-14 | EC | Electronic clutch | Tri-City Electronics | TE-51180 | Steady rate | 2.5 |   |   | 40000 |   |
| TC-14 | TN | Belt tensioner | Byron Spring | BS-771 | Weibull |   | 3.5 | 15000 | 13496 |   |
| TC-14 | BR | Idler bearing | Fenton Bearing | FB-6203-X | Weibull |   | 1.6 | 19000 | 17035 |   |
| TC-15 | V | Mixing valve | Montrose Valve | MV-455 | Steady rate | 1.5 |   |   | 66667 |   |
| TC-15 | MA | Coolant motor A | Lapeer Motor Products | LM-2240 | Steady rate | 4 |   |   | 25000 | Rate while both motors run. Alone rate is 11.0. Rig holds the motor at shared load. |
| TC-15 | MB | Coolant motor B | Corunna Drives | CD-118 | Steady rate | 7 |   |   | 14286 | Rate while both motors run. Alone rate is 9.5. Rig holds the motor at shared load. |
| TC-16 | C | Connector | Linden Harness | LH-9P | Steady rate | 1 |   |   | 100000 |   |
| TC-16 | BA | Control board A | Tri-City Electronics | TE-60031 | Steady rate | 3 |   |   | 23810 | Own rate only. Rig supply sees the same surges, so the rig life includes them. |
| TC-16 | BB | Control board B | Davison Circuit | DC-442 | Steady rate | 5 |   |   | 16129 | Own rate only. Rig supply sees the same surges, so the rig life includes them. |
| TC-17 | P | Assist pump | Durand Fluid Parts | DF-3300 | Steady rate | 2.5 |   |   | 60000 | Rate at duty factor 1. Rig parts ran at duty factors drawn from the fleet mix. |
| TC-17 | H1 | Hose, left | Owosso Elastomer | OE-58L | Steady rate | 6 |   |   | 25000 | Rate at duty factor 1. Rig parts ran at duty factors drawn from the fleet mix. |
| TC-17 | H2 | Hose, right | Byron Hose | BH-58R | Steady rate | 10 |   |   | 15000 | Rate at duty factor 1. Rig parts ran at duty factors drawn from the fleet mix. |
| TC-18 | HG | Housing | Argentine Castings | AC-1902 | Steady rate | 1.2 |   |   | 83333 |   |
| TC-18 | SL | Timed seal | Owosso Elastomer | OE-T9 | Even spread, 0 to 9,000 h |   |   |   | 4500 |   |
| TC-18 | BU | Backup seal | Fenton Bearing | FB-SK40 | Steady rate | 7 |   |   | 14286 |   |

**Sheet: Table**

| System | Part | Description | Caused share | Rate x drop | Finance split | OK to use rate x drop? | Comment |
|---|---|---|---|---|---|---|---|
| TC-11 | K | Controller |   |   |   |   |   |
| TC-11 | S1 | Torque sensor |   |   |   |   |   |
| TC-11 | S2 | Angle sensor |   |   |   |   |   |
| TC-11 | S3 | Rack position sensor |   |   |   |   |   |
| TC-12 | V1 | Primary inlet valve |   |   |   |   |   |
| TC-12 | V2 | Secondary inlet valve |   |   |   |   |   |
| TC-12 | X | Cross-over valve |   |   |   |   |   |
| TC-12 | V3 | Primary outlet valve |   |   |   |   |   |
| TC-12 | V4 | Secondary outlet valve |   |   |   |   |   |
| TC-13 | M | Drive motor |   |   |   |   |   |
| TC-13 | F1 | Fan, low side |   |   |   |   |   |
| TC-13 | F2 | Fan, high side |   |   |   |   |   |
| TC-14 | EC | Electronic clutch |   |   |   |   |   |
| TC-14 | TN | Belt tensioner |   |   |   |   |   |
| TC-14 | BR | Idler bearing |   |   |   |   |   |
| TC-15 | V | Mixing valve |   |   |   |   |   |
| TC-15 | MA | Coolant motor A |   |   |   |   |   |
| TC-15 | MB | Coolant motor B |   |   |   |   |   |
| TC-16 | C | Connector |   |   |   |   |   |
| TC-16 | BA | Control board A |   |   |   |   |   |
| TC-16 | BB | Control board B |   |   |   |   |   |
| TC-17 | P | Assist pump |   |   |   |   |   |
| TC-17 | H1 | Hose, left |   |   |   |   |   |
| TC-17 | H2 | Hose, right |   |   |   |   |   |
| TC-18 | HG | Housing |   |   |   |   |   |
| TC-18 | SL | Timed seal |   |   |   |   |   |
| TC-18 | BU | Backup seal |   |   |   |   |   |
