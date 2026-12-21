# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Curtis\_handoff\_2026-09-11.eml

[Open the file](inputs/Curtis_handoff_2026-09-11.eml) · email, 1 KB

```
From: Curtis Cruz <ccruz@uwharriegx.coop>
To: Vincent McCoy <vmccoy@uwharriegx.coop>
Cc: Luis Shaw <lshaw@uwharriegx.coop>
Date: Fri, 11 Sep 2026 17:46:12 -0400
Subject: NT-26-04 handoff, all three runs green

Vincent,

All three runs are done and captured. Harness summary:

Run   Nodes   T95 run figure   Median T95   Delivery   A1     A2
R1      600        792 ms         692 ms     100.0%    pass   pass
R2    1,200      1,169 ms         931 ms     100.0%    pass   pass
R3    1,200        880 ms         729 ms     100.0%    pass   pass

R3 also covers A3. The summary script works on nodes that reported for the
whole run, so the 120 we killed are not in the R3 row.

A4: gateways in R2 received 17.3 GB a month of block payload on average.
Luis has the new allowance at 28, so pass.

Mesh looks healthy. Mean degree in R2 is 6.8 and no gateway is under 5, which
is D_low. A few "peer limit" and "mesh full" warnings in the log, nothing I
would hold up for. R2 is close to the 1,200 limit so for the rollout I would
raise max_peers from 50 to 200 on everything to buy headroom. With that I am
comfortable going to 2,400.

Captures are on the share under NT-26-04. The lab cage is booked to us again
from Monday 21 September for two weeks, same 20 hosts, if you want another run.

I am on leave from tomorrow until 5 October and will be off grid for most of it.

Curtis
```

## NOR-2026-08\_network\_operations.pdf

[Open the file](inputs/NOR-2026-08_network_operations.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Network Operations Monthly Report, August 2026
Uwharrie Grid Exchange Cooperative. Prepared by Patrick Bell, Network Operations. Issued 3
September 2026. Ref NOR-2026-08.
1. Fleet
Class
In service 31 Aug
Change in month
Availability
core
64
0
99.99%
office
330
+3
99.71%
gateway
246
+5
98.94%
Total
640
+8
2. Ledger service
Measure
June
July
August
Blocks finalized
86,392
89,271
89,268
Slots without a block
8
9
12
Block spread, 95% of nodes, median block (ms)
918
924
930
Block spread, 95% of nodes, 95th percentile block (ms)
1,038
1,049
1,060
Votes cast on time
99.6%
99.5%
99.4%
Mean block size (bytes)
58,900
59,700
60,200
Block spread is taken from the node telemetry beacon on all in-service nodes, with clocks disciplined to
GPS at the cores and NTP elsewhere. It is timed from the proposer publishing.
3. Gateway data
Mean use was 36.0 GB per SIM for August, scaled to 30 days. Block payload made up 34.1 GB and
everything else (votes, telemetry, peer gossip, remote management) 1.9 GB. The pooled plan is 50 GB
per SIM until 30 September.
4. Validators
Validator
Node site
Blocks proposed
Votes on time
V01
CLT1
4,239
99.7%
V02
RDU1
4,229
99.2%
V03
CLT1
4,276
99.2%
V04
CLT1
4,259
99.3%
V05
RDU1
4,211
99.8%
V06
CLT1
4,218
99.4%
V07
CLT1
4,230
99.5%
V08
CLT1
4,285
99.3%
V09
GSP1
4,215
99.5%
V10
GSP1
4,248
99.4%

--- page 2 of 2 ---
Validator
Node site
Blocks proposed
Votes on time
V11
CLT1
4,213
99.3%
V12
RDU1
4,244
99.5%
V13
CLT1
4,270
99.5%
V14
CLT1
4,286
99.7%
V15
CLT1
4,259
99.6%
V16
RDU1
4,264
99.8%
V17
CLT1
4,260
99.7%
V18
CLT1
4,283
99.8%
V19
RDU1
4,266
99.6%
V20
GSP1
4,227
99.2%
V21
CLT1
4,286
99.7%
5. Events
Date
Event
Effect
6 Aug
Blue Ridge Mobile tower work near Albemarle, 01:10 to 03:40
11 gateways offline, caught up on return
13 Aug
uledgerd 3.8.2 rolled to the last 40 office nodes
None
19 Aug
Storm, Duplin and Sampson counties
23 gateways and 4 office nodes offline up to 9 h
27 Aug
RDU1 switch firmware, one half rack at a time
None
6. Coming up
14 November: CLT1 facility power maintenance, A feed only, 00:00 to 06:00. The landlord expects no
loss of load.
1 October: LTE plans change, see Field Connectivity.
```

## NT-26-04\_test\_plan\_revC.docx

[Open the file](inputs/NT-26-04_test_plan_revC.docx) · Word document, 39 KB

Uwharrie Grid Exchange Cooperative, Network Engineering  
Rev C, 28 August 2026. Prepared by Curtis Cruz. Approved by Vincent McCoy.

#### 1. Purpose

Find out how the interval ledger's peer-to-peer network behaves as it grows past its present 640 nodes, ahead of the gateway onboarding that takes it to about 2,400. Results go to the Member Onboarding Committee.

#### 2. Network under test

The ledger records 5-minute energy intervals exchanged between member cooperatives. A block is published every 30 seconds by one of 21 validators and spreads over a single gossipsub topic. Validators vote 1,200 ms after the proposer publishes. Member nodes settle against the last block they hold.

| **Class** | **Where it runs**                                                   | **Uplink**                       | **Role**                                      |
|-----------|---------------------------------------------------------------------|----------------------------------|-----------------------------------------------|
| core      | Colocation sites CLT1 (Charlotte), RDU1 (Morrisville), GSP1 (Greer) | 1 Gbps                           | Full node. 21 of them are the validators.     |
| office    | Member cooperative offices                                          | 20 Mbps business line, static IP | Full node, member applications                |
| gateway   | Substations and member-owned generation sites                       | LTE, 5 Mbps up                   | Light full node on ARM, posts meter intervals |

Validators in the testbed keep their production site assignments.

#### 3. Runs

| **Run** | **Date (start UTC)** | **Nodes** | **core / office / gateway** | **Hosts** | **What happens**                                                                                                           |
|---------|----------------------|-----------|-----------------------------|-----------|----------------------------------------------------------------------------------------------------------------------------|
| R1      | 9 Sep 2026, 14:00    | 600       | 60 / 300 / 240              | 10        | Steady state, 60 min                                                                                                       |
| R2      | 10 Sep 2026, 14:00   | 1,200     | 84 / 396 / 720              | 20        | Steady state, 60 min                                                                                                       |
| R3      | 11 Sep 2026, 13:00   | 1,200     | 84 / 396 / 720              | 20        | At T+20, 120 containers chosen uniformly at random are killed. They restart at T+30. Validators are exempt. Run ends T+60. |

Each run is 120 blocks. Synthetic blocks average 60,000 bytes, the size forecast for 2,400 nodes, so block size is held constant between runs. All runs use the fleet config, uledger.yaml at 7c1e0f.

The R2 class mix follows the onboarding forecast of March 2026.

#### 4. Testbed

Twenty identical hosts (64 cores, 256 GB) in the CLT1 lab cage, 60 containers on each. Containers are placed on hosts at random, fresh for R1 and again for R2; R3 reuses the R2 placement. Each container is pinned to a CPU quota that matches block validation time on the real hardware for its class. WAN delay, uplink rate and carrier NAT are emulated with shape_host.sh, using the link profile from the June field survey. Hosts take time from ctl01 by chrony. All containers on a host read the host clock.

#### 5. Measurement

- In service: a node is in service from the moment its container starts until it stops.

- T95 of a block: time from the proposer publishing it until 95% of in-service nodes hold it. A block that never reaches 95% counts as over any limit.

- Run figure: the 95th percentile of T95 across the 120 blocks of the run, nearest rank.

- Delivery: share of in-service node and block pairs where the node received the block before the next slot.

- Gateway data: mean LTE use per gateway, scaled to a 30-day month.

#### 6. Acceptance criteria

| **ID** | **Criterion**                 | **Limit**                                             |
|--------|-------------------------------|-------------------------------------------------------|
| A1     | Run figure for T95, every run | 1,200 ms or less                                      |
| A2     | Delivery, every run           | 99.5% or more                                         |
| A3     | Churn                         | A1 and A2 both hold in R3 over the whole run          |
| A4     | Gateway data                  | Within the SIM allowance in force from 1 October 2026 |

#### 7. Capture files

| **File**       | **Contents**                                                                                                                                                                                                       |
|----------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| nodes.csv      | One row per node: class, region, site, access, validator flag, host in each run                                                                                                                                    |
| arrivals.csv   | One row per node per run, one column per block. First receipt of the block in ms after the nominal slot start, read from the local clock. Blank: not received. The proposer's own row holds its publish time.      |
| blocks.csv     | Proposer, size and publish time (ms after slot start, proposer's local clock)                                                                                                                                      |
| mesh_links.csv | Block-topic mesh links up at each snapshot (t_min, minutes from start). Round-trip time from the libp2p ping on that connection. Block payload bytes each way since the previous snapshot or the start of the run. |
| trace_r2.csv   | For 12 blocks in R2, the peer that delivered the block first. via: mesh = pushed, iwant = requested after a gossip notice                                                                                          |
| harness.log    | Controller, host and container events, output of chronyc tracking every 10 min                                                                                                                                     |

#### 8. Revision history

| **Rev** | **Date**    | **Change**                                                    |
|---------|-------------|---------------------------------------------------------------|
| A       | 14 Jul 2026 | First issue                                                   |
| B       | 11 Aug 2026 | R3 kill raised from 5% to 10%. Lab cage hosts confirmed (20). |
| C       | 28 Aug 2026 | A4 added. Partition run dropped for time.                     |

## arrivals.csv

[Open the file](inputs/arrivals.csv) · CSV table, 1.4 MB

| run | node | b001 | b002 | b003 | b004 | b005 | b006 | b007 | b008 | b009 | b010 | b011 | b012 | b013 | b014 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | n0001 | 950 | 894 | 666 | 858 | 801 | 796 | 470 | 711 | 785 | 688 | 849 | 380 | 807 | 678 |
| R1 | n0002 | 894 | 959 | 769 | 855 | 837 | 878 | 435 | 774 | 792 | 805 | 854 | 250 | 821 | 827 |
| R1 | n0003 | 311 | 403 | 250 | 302 | 348 | 429 | 51 | 213 | 385 | 240 | 451 | 60 | 334 | 262 |
| R1 | n0004 | 444 | 373 | 239 | 373 | 352 | 382 | -188 | 311 | 186 | 401 | 133 | 35 | 410 | 313 |
| R1 | n0005 | 533 | 440 | 462 | 467 | 454 | 190 | -33 | 454 | 321 | 436 | 389 | 21 | 411 | 474 |
| R1 | n0006 | 515 | 478 | 367 | 440 | 517 | 424 | 139 | 400 | 375 | 430 | 503 | 105 | 402 | 381 |
| R1 | n0007 | 559 | 338 | 373 | 429 | 545 | 331 | 37 | 369 | 395 | 363 | 421 | 54 | 541 | 409 |
| R1 | n0008 | 198 | 478 | 438 | 481 | 531 | 484 | 136 | 449 | 348 | 472 | 585 | 85 | 284 | 450 |
| R1 | n0009 | 452 | 513 | 354 | 261 | 308 | 393 | 71 | 340 | 366 | 357 | 358 | -76 | 400 | 369 |
| R1 | n0010 | 777 | 728 | 706 | 802 | 835 | 891 | 395 | 777 | 660 | 841 | 838 | 223 | 768 | 606 |
| R1 | n0011 | 271 | 290 | 206 | 315 | 423 | 457 | -33 | 263 | 166 | 333 | 401 | -18 | 272 | 238 |
| R1 | n0012 | 414 | 409 | 411 | 32 | 428 | 300 | 67 | 383 | 368 | 450 | 354 | 97 | 464 | 433 |
| R1 | n0013 | 531 | 355 | 304 | 201 | 481 | 206 | -147 | 299 | 215 | 361 | 175 | 30 | 315 | 319 |
| R1 | n0014 | 166 | 496 | 495 | 436 | 490 | 447 | 157 | 450 | 341 | 497 | 603 | 76 | 249 | 467 |
| R1 | n0015 | 439 | 320 | 180 | 360 | 358 | 379 | -23 | 230 | 157 | 298 | 291 | -53 | 334 | 211 |
| R1 | n0016 | 280 | 222 | 357 | 167 | 436 | 203 | 81 | 343 | 338 | 350 | 401 | 28 | 333 | 394 |
| R1 | n0017 | 869 | 783 | 720 | 762 | 833 | 709 | 366 | 714 | 693 | 726 | 741 | 406 | 815 | 709 |
| R1 | n0018 | 487 | 266 | 245 | 343 | 481 | 479 | 15 | 278 | 168 | 336 | 490 | 28 | 447 | 262 |
| R1 | n0019 | 727 | 657 | 493 | 628 | 607 | 708 | 232 | 750 | 693 | 620 | 633 | 177 | 563 | 665 |
| R1 | n0020 | 408 | 304 | 139 | 315 | 324 | 330 | -38 | 197 | 159 | 265 | 347 | -77 | 291 | 167 |
| R1 | n0021 | 471 | 292 | 318 | 451 | 432 | 331 | 15 | 274 | 361 | 342 | 469 | -34 | 381 | 355 |
| R1 | n0022 | 430 | 393 | 45 | 341 | 255 | 278 | -4 | 56 | 241 | 72 | 419 | 29 | 364 | 61 |
| R1 | n0023 | 423 | 342 | 214 | 350 | 252 | 343 | 1 | 170 | 182 | 183 | 425 | -223 | 317 | 233 |
| R1 | n0024 | 307 | 469 | 321 | 488 | 474 | 502 | 149 | 423 | 337 | 437 | 539 | 53 | 423 | 356 |
| R1 | n0025 | 386 | 277 | 401 | 379 | 398 | 498 | 37 | 366 | 342 | 347 | 526 | 89 | 522 | 381 |
| R1 | n0026 | 494 | 296 | 339 | 344 | 472 | 365 | 128 | 270 | 320 | 268 | 497 | 60 | 435 | 291 |
| R1 | n0027 | 434 | 435 | 325 | 377 | 335 | 369 | 16 | 308 | 290 | 284 | 453 | -116 | 404 | 328 |
| R1 | n0028 | 887 | 843 | 779 | 847 | 688 | 696 | 291 | 743 | 794 | 736 | 687 | 305 | 710 | 808 |
| R1 | n0029 | 275 | 334 | 286 | 226 | 474 | 307 | 19 | 287 | 307 | 313 | 437 | -61 | 358 | 293 |
| R1 | n0030 | 434 | 414 | 70 | 309 | 231 | 247 | -35 | 36 | 277 | 52 | 387 | 11 | 377 | 84 |
| R1 | n0031 | 323 | 244 | 202 | 296 | 338 | 377 | -34 | 140 | 98 | 147 | 428 | 29 | 238 | 200 |
| R1 | n0032 | 226 | 382 | 399 | 392 | 400 | 490 | -63 | 362 | 334 | 342 | 441 | 32 | 317 | 426 |
| R1 | n0033 | 356 | 420 | 326 | 479 | 413 | 256 | 83 | 253 | 154 | 264 | 472 | 3 | 199 | 311 |
| R1 | n0034 | 770 | 900 | 787 | 926 | 865 | 795 | 221 | 768 | 721 | 809 | 554 | 242 | 883 | 687 |
| R1 | n0035 | 789 | 798 | 693 | 691 | 707 | 772 | 235 | 753 | 740 | 746 | 716 | 103 | 673 | 719 |
| R1 | n0036 | 234 | 354 | 355 | 394 | 214 | 239 | 81 | 330 | 356 | 396 | 479 | -97 | 70 | 379 |
| R1 | n0037 | 60 | 445 | 370 | 314 | 366 | 329 | 21 | 314 | 230 | 366 | 556 | 35 | 138 | 357 |
| R1 | n0038 | 430 | 416 | 460 | 416 | 438 | 284 | 20 | 431 | 414 | 464 | 405 | -23 | 344 | 549 |
| R1 | n0039 | 270 | 270 | 482 | 392 | 261 | 521 | -64 | 391 | 390 | 398 | 554 | 32 | 338 | 459 |
| R1 | n0040 | 518 | 463 | 369 | 346 | 273 | 248 | -283 | 394 | 355 | 497 | 117 | -101 | 447 | 413 |
| R1 | n0041 | 378 | 259 | 178 | 282 | 362 | 298 | -112 | 154 | 206 | 176 | 380 | -23 | 320 | 202 |
| R1 | n0042 | 299 | 509 | 353 | 474 | 519 | 544 | 176 | 460 | 371 | 466 | 580 | 85 | 357 | 404 |
| R1 | n0043 | 282 | 397 | 252 | 418 | 277 | 285 | 57 | 212 | 375 | 222 | 457 | -11 | 118 | 252 |
| R1 | n0044 | 345 | 130 | 345 | 246 | 429 | 177 | 6 | 377 | 299 | 419 | 420 | 45 | 364 | 358 |
| R1 | n0045 | 251 | 339 | 446 | 330 | 332 | 422 | -90 | 408 | 306 | 375 | 445 | -137 | 363 | 476 |
| R1 | n0046 | 406 | 362 | 324 | 352 | 212 | 297 | 25 | 274 | 170 | 348 | 372 | -165 | 371 | 317 |
| R1 | n0047 | 363 | 412 | 311 | 343 | 384 | 489 | 106 | 259 | 402 | 304 | 501 | 19 | 336 | 312 |
| R1 | n0048 | 261 | 388 | 213 | 257 | 428 | 334 | 23 | 274 | 230 | 342 | 372 | -88 | 255 | 233 |
| R1 | n0049 | 836 | 836 | 791 | 794 | 831 | 811 | 421 | 770 | 744 | 806 | 771 | 264 | 833 | 772 |
| R1 | n0050 | 337 | 361 | 336 | 301 | 372 | 393 | -134 | 270 | 355 | 339 | 415 | -95 | 352 | 369 |
| R1 | n0051 | 276 | 510 | 283 | 507 | 436 | 541 | 170 | 399 | 371 | 398 | 504 | 69 | 383 | 331 |
| R1 | n0052 | 465 | 230 | 255 | 261 | 450 | 352 | -40 | 293 | 93 | 367 | 431 | 32 | 389 | 274 |
| R1 | n0053 | 397 | 279 | 260 | 405 | 445 | 428 | -7 | 327 | 132 | 341 | 356 | 50 | 395 | 309 |
| R1 | n0054 | 512 | 357 | 394 | 367 | 480 | 484 | 107 | 294 | 288 | 379 | 544 | -19 | 447 | 355 |
| R1 | n0055 | 492 | 295 | 352 | 137 | 512 | 365 | 88 | 386 | 321 | 406 | 480 | 71 | 435 | 372 |
| R1 | n0056 | 494 | 402 | 339 | 345 | 440 | 418 | 117 | 270 | 324 | 267 | 497 | 58 | 398 | 291 |
| R1 | n0057 | 459 | 428 | 273 | 262 | 510 | 410 | 36 | 303 | 285 | 350 | 398 | 65 | 395 | 292 |
| R1 | n0058 | 397 | 448 | 114 | 430 | 331 | 370 | -62 | 136 | 326 | 149 | 242 | 30 | 430 | 139 |
| R1 | n0059 | 404 | 403 | 359 | 172 | 503 | 359 | -21 | 298 | 246 | 293 | 401 | -40 | 358 | 351 |

… (2,941 more rows and more columns in the original file)

## blocks.csv

[Open the file](inputs/blocks.csv) · CSV table, 16 KB

| run | block | slot\_start\_utc | proposer | size\_bytes | publish\_ms |
|---|---|---|---|---|---|
| R1 | b001 | 2026-09-09T14:00:00Z | n0037 | 60436 | 60 |
| R1 | b002 | 2026-09-09T14:00:30Z | n0199 | 60295 | 23 |
| R1 | b003 | 2026-09-09T14:01:00Z | n0022 | 58760 | 45 |
| R1 | b004 | 2026-09-09T14:01:30Z | n0012 | 58970 | 32 |
| R1 | b005 | 2026-09-09T14:02:00Z | n0116 | 58965 | 40 |
| R1 | b006 | 2026-09-09T14:02:30Z | n0120 | 56247 | 62 |
| R1 | b007 | 2026-09-09T14:03:00Z | n0265 | 60720 | 59 |
| R1 | b008 | 2026-09-09T14:03:30Z | n0030 | 58088 | 36 |
| R1 | b009 | 2026-09-09T14:04:00Z | n0203 | 64187 | 52 |
| R1 | b010 | 2026-09-09T14:04:30Z | n0030 | 62203 | 52 |
| R1 | b011 | 2026-09-09T14:05:00Z | n0112 | 63426 | 24 |
| R1 | b012 | 2026-09-09T14:05:30Z | n0091 | 63578 | 49 |
| R1 | b013 | 2026-09-09T14:06:00Z | n0208 | 61063 | 50 |
| R1 | b014 | 2026-09-09T14:06:30Z | n0022 | 60811 | 61 |
| R1 | b015 | 2026-09-09T14:07:00Z | n0012 | 60826 | 52 |
| R1 | b016 | 2026-09-09T14:07:30Z | n0176 | 61636 | 23 |
| R1 | b017 | 2026-09-09T14:08:00Z | n0116 | 61837 | 36 |
| R1 | b018 | 2026-09-09T14:08:30Z | n0091 | 60715 | 41 |
| R1 | b019 | 2026-09-09T14:09:00Z | n0012 | 65311 | 57 |
| R1 | b020 | 2026-09-09T14:09:30Z | n0118 | 57739 | 41 |
| R1 | b021 | 2026-09-09T14:10:00Z | n0108 | 60532 | 21 |
| R1 | b022 | 2026-09-09T14:10:30Z | n0265 | 58982 | 28 |
| R1 | b023 | 2026-09-09T14:11:00Z | n0118 | 61054 | 52 |
| R1 | b024 | 2026-09-09T14:11:30Z | n0142 | 58491 | 45 |
| R1 | b025 | 2026-09-09T14:12:00Z | n0138 | 60061 | 47 |
| R1 | b026 | 2026-09-09T14:12:30Z | n0012 | 62136 | 31 |
| R1 | b027 | 2026-09-09T14:13:00Z | n0022 | 58765 | 44 |
| R1 | b028 | 2026-09-09T14:13:30Z | n0138 | 60539 | 35 |
| R1 | b029 | 2026-09-09T14:14:00Z | n0112 | 54677 | 50 |
| R1 | b030 | 2026-09-09T14:14:30Z | n0179 | 61022 | 47 |
| R1 | b031 | 2026-09-09T14:15:00Z | n0037 | 59580 | 38 |
| R1 | b032 | 2026-09-09T14:15:30Z | n0022 | 54216 | 39 |
| R1 | b033 | 2026-09-09T14:16:00Z | n0199 | 61620 | 35 |
| R1 | b034 | 2026-09-09T14:16:30Z | n0247 | 55161 | 40 |
| R1 | b035 | 2026-09-09T14:17:00Z | n0112 | 64506 | 23 |
| R1 | b036 | 2026-09-09T14:17:30Z | n0179 | 64459 | 36 |
| R1 | b037 | 2026-09-09T14:18:00Z | n0030 | 63089 | 34 |
| R1 | b038 | 2026-09-09T14:18:30Z | n0265 | 60013 | 50 |
| R1 | b039 | 2026-09-09T14:19:00Z | n0199 | 59382 | 35 |
| R1 | b040 | 2026-09-09T14:19:30Z | n0142 | 54961 | 58 |
| R1 | b041 | 2026-09-09T14:20:00Z | n0208 | 55118 | 53 |
| R1 | b042 | 2026-09-09T14:20:30Z | n0022 | 57554 | 57 |
| R1 | b043 | 2026-09-09T14:21:00Z | n0247 | 62411 | 57 |
| R1 | b044 | 2026-09-09T14:21:30Z | n0120 | 60972 | 30 |
| R1 | b045 | 2026-09-09T14:22:00Z | n0037 | 60499 | 40 |
| R1 | b046 | 2026-09-09T14:22:30Z | n0247 | 60155 | 42 |
| R1 | b047 | 2026-09-09T14:23:00Z | n0121 | 59405 | 43 |
| R1 | b048 | 2026-09-09T14:23:30Z | n0118 | 57259 | 41 |
| R1 | b049 | 2026-09-09T14:24:00Z | n0121 | 60312 | 19 |
| R1 | b050 | 2026-09-09T14:24:30Z | n0030 | 56838 | 34 |
| R1 | b051 | 2026-09-09T14:25:00Z | n0179 | 63993 | 42 |
| R1 | b052 | 2026-09-09T14:25:30Z | n0142 | 57307 | 51 |
| R1 | b053 | 2026-09-09T14:26:00Z | n0138 | 63594 | 55 |
| R1 | b054 | 2026-09-09T14:26:30Z | n0179 | 59860 | 31 |
| R1 | b055 | 2026-09-09T14:27:00Z | n0208 | 58519 | 54 |
| R1 | b056 | 2026-09-09T14:27:30Z | n0121 | 60124 | 27 |
| R1 | b057 | 2026-09-09T14:28:00Z | n0108 | 58806 | 40 |
| R1 | b058 | 2026-09-09T14:28:30Z | n0030 | 59115 | 29 |
| R1 | b059 | 2026-09-09T14:29:00Z | n0118 | 61069 | 24 |

… (301 more rows in the original file)

## harness.log

[Open the file](inputs/harness.log) · log, 172 KB

```
2026-09-09T13:38:00.000Z ctl01 harness[2210]: NT-26-04 R1 prepare nodes=600 hosts=10 image=uledgerd:3.8.2 cfg=uledger.yaml@7c1e0f
2026-09-09T13:40:13.243Z h07 shape_host[6187]: 60 containers attached to br-gossip, qdisc installed on eth0/ifb0, cgnat rules 31 ok
2026-09-09T13:40:14.972Z h01 shape_host[6933]: 60 containers attached to br-gossip, qdisc installed on eth0/ifb0, cgnat rules 17 ok
2026-09-09T13:40:16.184Z h10 shape_host[8501]: 60 containers attached to br-gossip, qdisc installed on eth0/ifb0, cgnat rules 32 ok
2026-09-09T13:40:25.258Z h02 shape_host[7253]: 60 containers attached to br-gossip, qdisc installed on eth0/ifb0, cgnat rules 21 ok
2026-09-09T13:40:31.921Z h08 shape_host[5285]: 60 containers attached to br-gossip, qdisc installed on eth0/ifb0, cgnat rules 25 ok
2026-09-09T13:40:49.036Z h03 shape_host[7159]: 60 containers attached to br-gossip, qdisc installed on eth0/ifb0, cgnat rules 22 ok
2026-09-09T13:40:58.207Z h09 shape_host[8135]: 60 containers attached to br-gossip, qdisc installed on eth0/ifb0, cgnat rules 24 ok
2026-09-09T13:41:03.782Z h05 shape_host[5840]: 60 containers attached to br-gossip, qdisc installed on eth0/ifb0, cgnat rules 24 ok
2026-09-09T13:41:05.057Z h06 shape_host[7905]: 60 containers attached to br-gossip, qdisc installed on eth0/ifb0, cgnat rules 22 ok
2026-09-09T13:41:09.246Z h04 shape_host[7709]: 60 containers attached to br-gossip, qdisc installed on eth0/ifb0, cgnat rules 22 ok
2026-09-09T13:43:00.072Z h03 compose[5511]: 60/60 containers running
2026-09-09T13:43:06.070Z h08 compose[5641]: 60/60 containers running
2026-09-09T13:43:37.131Z h06 compose[7710]: 60/60 containers running
2026-09-09T13:43:48.525Z h02 compose[8709]: 60/60 containers running
2026-09-09T13:43:59.950Z h04 compose[3758]: 60/60 containers running
2026-09-09T13:44:08.631Z h10 compose[8706]: 60/60 containers running
2026-09-09T13:44:10.534Z h05 compose[7772]: 60/60 containers running
2026-09-09T13:44:14.105Z h07 compose[3470]: 60/60 containers running
2026-09-09T13:44:14.693Z h01 compose[5358]: 60/60 containers running
2026-09-09T13:44:19.322Z h09 compose[4175]: 60/60 containers running
2026-09-09T13:59:30.000Z ctl01 harness[2210]: R1 warm-up complete, capture on
2026-09-09T14:00:00.000Z ctl01 harness[2210]: R1 start T+0
2026-09-09T14:00:12.726Z h01 chronyc tracking: Reference ID : 0A3C0001 (ctl01) | Stratum : 4 | System time : 0.000527312 seconds slow of NTP time | Last offset : +0.000078298 seconds | RMS offset : 0.000155477 seconds | Frequency : 8.156 ppm slow | Leap status : Normal
2026-09-09T14:00:13.427Z h02 chronyc tracking: Reference ID : 0A3C0001 (ctl01) | Stratum : 4 | System time : 0.000848399 seconds slow of NTP time | Last offset : -0.000022919 seconds | RMS offset : 0.000105061 seconds | Frequency : 12.855 ppm slow | Leap status : Normal
2026-09-09T14:00:14.145Z h03 chronyc tracking: Reference ID : 0A3C0001 (ctl01) | Stratum : 4 | System time : 0.001547277 seconds slow of NTP time | Last offset : -0.000012181 seconds | RMS offset : 0.000076149 seconds | Frequency : 15.259 ppm slow | Leap status : Normal
2026-09-09T14:00:14.941Z h04 chronyc tracking: Reference ID : 0A3C0001 (ctl01) | Stratum : 4 | System time : 0.383880000 seconds fast of NTP time | Last offset : +0.000090944 seconds | RMS offset : 0.000109676 seconds | Frequency : 10.418 ppm slow | Leap status : Normal
2026-09-09T14:00:15.501Z h05 chronyc tracking: Reference ID : 0A3C0001 (ctl01) | Stratum : 4 | System time : 0.001555913 seconds fast of NTP time | Last offset : +0.000049094 seconds | RMS offset : 0.000092539 seconds | Frequency : 14.748 ppm slow | Leap status : Normal
2026-09-09T14:00:16.490Z h06 chronyc tracking: Reference ID : 0A3C0001 (ctl01) | Stratum : 4 | System time : 0.000211547 seconds slow of NTP time | Last offset : +0.000027864 seconds | RMS offset : 0.000112464 seconds | Frequency : 8.036 ppm slow | Leap status : Normal
2026-09-09T14:00:17.123Z h07 chronyc tracking: Reference ID : 0A3C0001 (ctl01) | Stratum : 4 | System time : 0.001202751 seconds slow of NTP time | Last offset : -0.000003861 seconds | RMS offset : 0.000129917 seconds | Frequency : 7.017 ppm slow | Leap status : Normal
2026-09-09T14:00:17.743Z h08 chronyc tracking: Reference ID : 0A3C0001 (ctl01) | Stratum : 4 | System time : 0.001586543 seconds fast of NTP time | Last offset : -0.000004278 seconds | RMS offset : 0.000117315 seconds | Frequency : 16.938 ppm slow | Leap status : Normal
2026-09-09T14:00:18.347Z h09 chronyc tracking: Reference ID : 0A3C0001 (ctl01) | Stratum : 4 | System time : 0.002444782 seconds fast of NTP time | Last offset : +0.000045222 seconds | RMS offset : 0.000130905 seconds | Frequency : 13.172 ppm slow | Leap status : Normal
2026-09-09T14:00:19.391Z h10 chronyc tracking: Reference ID : 0A3C0001 (ctl01) | Stratum : 4 | System time : 0.001504959 seconds slow of NTP time | Last offset : +0.000025549 seconds | RMS offset : 0.000130820 seconds | Frequency : 6.123 ppm slow | Leap status : Normal
2026-09-09T14:00:26.726Z h01 node_exporter: load1=17.76 cpu_busy=33.2% mem_avail=67.7GiB eth0_drop=0 nf_conntrack=2593
2026-09-09T14:00:27.427Z h02 node_exporter: load1=12.68 cpu_busy=31.9% mem_avail=58.5GiB eth0_drop=0 nf_conntrack=3675
2026-09-09T14:00:28.145Z h03 node_exporter: load1=18.71 cpu_busy=26.4% mem_avail=62.8GiB eth0_drop=0 nf_conntrack=2612
2026-09-09T14:00:28.941Z h04 node_exporter: load1=17.22 cpu_busy=36.5% mem_avail=68.2GiB eth0_drop=0 nf_conntrack=2186
2026-09-09T14:00:29.501Z h05 node_exporter: load1=15.51 cpu_busy=32.7% mem_avail=75.1GiB eth0_drop=0 nf_conntrack=2711
2026-09-09T14:00:30.490Z h06 node_exporter: load1=16.33 cpu_busy=37.6% mem_avail=68.4GiB eth0_drop=0 nf_conntrack=2612
2026-09-09T14:00:31.123Z h07 node_exporter: load1=14.14 cpu_busy=25.3% mem_avail=60.3GiB eth0_drop=0 nf_conntrack=3587
2026-09-09T14:00:31.743Z h08 node_exporter: load1=15.40 cpu_busy=27.6% mem_avail=79.4GiB eth0_drop=0 nf_conntrack=3232
2026-09-09T14:00:32.347Z h09 node_exporter: load1=16.77 cpu_busy=26.6% mem_avail=77.3GiB eth0_drop=0 nf_conntrack=3682
2026-09-09T14:00:33.391Z h10 node_exporter: load1=16.99 cpu_busy=36.0% mem_avail=64.6GiB eth0_drop=0 nf_conntrack=3306
2026-09-09T14:03:22.692Z h10 uledgerd[n0061]: WARN dial n0011: remote closed: peer limit (50/50)
2026-09-09T14:07:33.157Z h09 uledgerd[n0541]: WARN graft n0040 refused: mesh full (12/12), backoff 60s
2026-09-09T14:08:15.555Z h05 uledgerd[n0543]: WARN dial n0299: remote closed: peer limit (50/50)
2026-09-09T14:10:13.045Z h01 chronyc tracking: Reference ID : 0A3C0001 (ctl01) | Stratum : 4 | System time : 0.000527312 seconds slow of NTP time | Last offset : +0.000080342 seconds | RMS offset : 0.000081753 seconds | Frequency : 18.627 ppm slow | Leap status : Normal
2026-09-09T14:10:13.665Z h02 chronyc tracking: Reference ID : 0A3C0001 (ctl01) | Stratum : 4 | System time : 0.000848399 seconds slow of NTP time | Last offset : +0.000077261 seconds | RMS offset : 0.000172302 seconds | Frequency : 8.683 ppm slow | Leap status : Normal
2026-09-09T14:10:14.118Z h03 chronyc tracking: Reference ID : 0A3C0001 (ctl01) | Stratum : 4 | System time : 0.001547277 seconds slow of NTP time | Last offset : -0.000000199 seconds | RMS offset : 0.000122638 seconds | Frequency : 13.342 ppm slow | Leap status : Normal
2026-09-09T14:10:15.142Z h04 chronyc tracking: Reference ID : 0A3C0001 (ctl01) | Stratum : 4 | System time : 0.377880000 seconds fast of NTP time | Last offset : -0.000074119 seconds | RMS offset : 0.000138786 seconds | Frequency : 11.143 ppm slow | Leap status : Normal
2026-09-09T14:10:15.687Z h05 chronyc tracking: Reference ID : 0A3C0001 (ctl01) | Stratum : 4 | System time : 0.001555913 seconds fast of NTP time | Last offset : -0.000036741 seconds | RMS offset : 0.000125195 seconds | Frequency : 15.365 ppm slow | Leap status : Normal
2026-09-09T14:10:16.386Z h06 chronyc tracking: Reference ID : 0A3C0001 (ctl01) | Stratum : 4 | System time : 0.000211547 seconds slow of NTP time | Last offset : -0.000019714 seconds | RMS offset : 0.000103931 seconds | Frequency : 6.417 ppm slow | Leap status : Normal
2026-09-09T14:10:16.938Z h07 chronyc tracking: Reference ID : 0A3C0001 (ctl01) | Stratum : 4 | System time : 0.001202751 seconds slow of NTP time | Last offset : +0.000006771 seconds | RMS offset : 0.000118142 seconds | Frequency : 12.015 ppm slow | Leap status : Normal
2026-09-09T14:10:17.952Z h08 chronyc tracking: Reference ID : 0A3C0001 (ctl01) | Stratum : 4 | System time : 0.001586543 seconds fast of NTP time | Last offset : -0.000022771 seconds | RMS offset : 0.000167423 seconds | Frequency : 4.851 ppm slow | Leap status : Normal
2026-09-09T14:10:18.377Z h09 chronyc tracking: Reference ID : 0A3C0001 (ctl01) | Stratum : 4 | System time : 0.002444782 seconds fast of NTP time | Last offset : +0.000028928 seconds | RMS offset : 0.000100154 seconds | Frequency : 4.913 ppm slow | Leap status : Normal
2026-09-09T14:10:19.096Z h10 chronyc tracking: Reference ID : 0A3C0001 (ctl01) | Stratum : 4 | System time : 0.001504959 seconds slow of NTP time | Last offset : -0.000009471 seconds | RMS offset : 0.000151955 seconds | Frequency : 4.614 ppm slow | Leap status : Normal
2026-09-09T14:10:27.045Z h01 node_exporter: load1=15.70 cpu_busy=30.1% mem_avail=68.9GiB eth0_drop=0 nf_conntrack=2373
2026-09-09T14:10:27.665Z h02 node_exporter: load1=17.91 cpu_busy=34.6% mem_avail=61.0GiB eth0_drop=0 nf_conntrack=3239
2026-09-09T14:10:28.118Z h03 node_exporter: load1=12.18 cpu_busy=25.2% mem_avail=72.6GiB eth0_drop=0 nf_conntrack=3500
2026-09-09T14:10:29.142Z h04 node_exporter: load1=16.76 cpu_busy=34.4% mem_avail=63.3GiB eth0_drop=0 nf_conntrack=3866
2026-09-09T14:10:29.687Z h05 node_exporter: load1=18.34 cpu_busy=24.9% mem_avail=58.2GiB eth0_drop=0 nf_conntrack=3381
2026-09-09T14:10:30.386Z h06 node_exporter: load1=15.77 cpu_busy=29.1% mem_avail=72.0GiB eth0_drop=0 nf_conntrack=3149
2026-09-09T14:10:30.938Z h07 node_exporter: load1=13.24 cpu_busy=38.0% mem_avail=63.9GiB eth0_drop=0 nf_conntrack=2710
2026-09-09T14:10:31.952Z h08 node_exporter: load1=17.98 cpu_busy=35.7% mem_avail=69.3GiB eth0_drop=0 nf_conntrack=2329
2026-09-09T14:10:32.377Z h09 node_exporter: load1=12.29 cpu_busy=36.9% mem_avail=69.6GiB eth0_drop=0 nf_conntrack=3650
2026-09-09T14:10:33.096Z h10 node_exporter: load1=15.86 cpu_busy=28.5% mem_avail=64.3GiB eth0_drop=0 nf_conntrack=3642
2026-09-09T14:20:12.726Z h01 chronyc tracking: Reference ID : 0A3C0001 (ctl01) | Stratum : 4 | System time : 0.000527312 seconds slow of NTP time | Last offset : -0.000086133 seconds | RMS offset : 0.000126815 seconds | Frequency : 17.072 ppm slow | Leap status : Normal
2026-09-09T14:20:13.666Z h02 chronyc tracking: Reference ID : 0A3C0001 (ctl01) | Stratum : 4 | System time : 0.000848399 seconds slow of NTP time | Last offset : -0.000083583 seconds | RMS offset : 0.000119351 seconds | Frequency : 5.246 ppm slow | Leap status : Normal
2026-09-09T14:20:14.415Z h03 chronyc tracking: Reference ID : 0A3C0001 (ctl01) | Stratum : 4 | System time : 0.001547277 seconds slow of NTP time | Last offset : +0.000028668 seconds | RMS offset : 0.000140399 seconds | Frequency : 15.001 ppm slow | Leap status : Normal
2026-09-09T14:20:15.022Z h04 chronyc tracking: Reference ID : 0A3C0001 (ctl01) | Stratum : 4 | System time : 0.371880000 seconds fast of NTP time | Last offset : +0.000058574 seconds | RMS offset : 0.000146808 seconds | Frequency : 15.190 ppm slow | Leap status : Normal
2026-09-09T14:20:15.834Z h05 chronyc tracking: Reference ID : 0A3C0001 (ctl01) | Stratum : 4 | System time : 0.001555913 seconds fast of NTP time | Last offset : +0.000074536 seconds | RMS offset : 0.000112415 seconds | Frequency : 8.664 ppm slow | Leap status : Normal
2026-09-09T14:20:16.331Z h06 chronyc tracking: Reference ID : 0A3C0001 (ctl01) | Stratum : 4 | System time : 0.000211547 seconds slow of NTP time | Last offset : +0.000021599 seconds | RMS offset : 0.000113394 seconds | Frequency : 14.879 ppm slow | Leap status : Normal

… (the rest is in the original file)
```

## mesh\_links.csv

[Open the file](inputs/mesh_links.csv) · CSV table, 713 KB

| run | t\_min | dialer | listener | rtt\_ms | bytes\_dialer\_to\_listener | bytes\_listener\_to\_dialer |
|---|---|---|---|---|---|---|
| R1 | 60 | n0001 | n0017 | 0.22 | 3471458 | 4315418 |
| R1 | 60 | n0001 | n0056 | 50.33 | 3811925 | 4741149 |
| R1 | 60 | n0264 | n0001 | 0.32 | 3477640 | 4312535 |
| R1 | 60 | n0271 | n0001 | 39.91 | 6775062 | 1628220 |
| R1 | 60 | n0346 | n0001 | 40.02 | 5628823 | 3358147 |
| R1 | 60 | n0350 | n0001 | 126.15 | 5932090 | 2578827 |
| R1 | 60 | n0414 | n0001 | 114.97 | 5077941 | 3837201 |
| R1 | 60 | n0514 | n0001 | 111.19 | 3736390 | 4789466 |
| R1 | 60 | n0535 | n0001 | 36.27 | 6389857 | 2177271 |
| R1 | 60 | n0002 | n0063 | 132.51 | 2540266 | 6635484 |
| R1 | 60 | n0002 | n0068 | 0.29 | 1866787 | 6217261 |
| R1 | 60 | n0002 | n0099 | 108.31 | 2707896 | 5798567 |
| R1 | 60 | n0002 | n0278 | 95.49 | 1989912 | 6584813 |
| R1 | 60 | n0002 | n0401 | 106.68 | 1464346 | 6952349 |
| R1 | 60 | n0537 | n0002 | 0.33 | 4423628 | 3732026 |
| R1 | 60 | n0003 | n0047 | 0.32 | 6345042 | 2371851 |
| R1 | 60 | n0003 | n0056 | 133.55 | 5505698 | 2870941 |
| R1 | 60 | n0105 | n0003 | 0.23 | 7137419 | 224818 |
| R1 | 60 | n0003 | n0407 | 134.97 | 3837973 | 4917496 |
| R1 | 60 | n0507 | n0003 | 0.2 | 5369089 | 3514034 |
| R1 | 60 | n0057 | n0004 | 54.58 | 3832104 | 5226643 |
| R1 | 60 | n0004 | n0155 | 0.24 | 3068978 | 4307232 |
| R1 | 60 | n0211 | n0004 | 34.6 | 4051379 | 4578363 |
| R1 | 60 | n0004 | n0244 | 0.33 | 5029784 | 2523720 |
| R1 | 60 | n0004 | n0398 | 0.29 | 5224211 | 2746395 |
| R1 | 60 | n0450 | n0004 | 55.99 | 2870187 | 5343596 |
| R1 | 60 | n0464 | n0004 | 32.29 | 4972906 | 3883363 |
| R1 | 60 | n0470 | n0004 | 56.92 | 2046827 | 6291578 |
| R1 | 60 | n0005 | n0131 | 118.01 | 3532855 | 4852921 |
| R1 | 60 | n0005 | n0286 | 122.57 | 2402136 | 6532478 |
| R1 | 60 | n0005 | n0544 | 113.93 | 3132001 | 5675571 |
| R1 | 60 | n0005 | n0548 | 0.18 | 1341717 | 5965171 |
| R1 | 60 | n0005 | n0551 | 0.32 | 3454427 | 4633102 |
| R1 | 60 | n0005 | n0558 | 121.13 | 2646825 | 5873599 |
| R1 | 60 | n0006 | n0185 | 111.52 | 3150013 | 5405127 |
| R1 | 60 | n0253 | n0006 | 0.24 | 3737150 | 4592859 |
| R1 | 60 | n0006 | n0324 | 0.19 | 236791 | 7072645 |
| R1 | 60 | n0006 | n0477 | 109.77 | 4928877 | 3535857 |
| R1 | 60 | n0006 | n0542 | 117.01 | 3142293 | 5686607 |
| R1 | 60 | n0006 | n0544 | 112.9 | 2600066 | 5740864 |
| R1 | 60 | n0263 | n0007 | 127.41 | 4818342 | 3924004 |
| R1 | 60 | n0007 | n0321 | 38.87 | 3376426 | 5437819 |
| R1 | 60 | n0351 | n0007 | 0.33 | 3835294 | 3893433 |
| R1 | 60 | n0369 | n0007 | 137.65 | 4788319 | 3901362 |
| R1 | 60 | n0498 | n0007 | 33.45 | 6123342 | 2645642 |
| R1 | 60 | n0571 | n0007 | 46.82 | 6541705 | 1855238 |
| R1 | 60 | n0053 | n0008 | 59.24 | 5995404 | 2811794 |
| R1 | 60 | n0127 | n0008 | 114.13 | 5038103 | 3306202 |
| R1 | 60 | n0140 | n0008 | 124.92 | 5752262 | 2562858 |
| R1 | 60 | n0231 | n0008 | 0.11 | 3771211 | 4036137 |
| R1 | 60 | n0372 | n0008 | 130.89 | 6399173 | 1995560 |
| R1 | 60 | n0008 | n0383 | 0.23 | 2720785 | 4886982 |
| R1 | 60 | n0008 | n0433 | 32.14 | 2647706 | 5735397 |
| R1 | 60 | n0088 | n0009 | 0.27 | 3959795 | 3899718 |
| R1 | 60 | n0009 | n0277 | 47.44 | 3184995 | 5559146 |
| R1 | 60 | n0343 | n0009 | 128.25 | 5253957 | 3499272 |
| R1 | 60 | n0431 | n0009 | 0.37 | 4588787 | 3159044 |
| R1 | 60 | n0484 | n0009 | 41.97 | 2959776 | 5295182 |
| R1 | 60 | n0496 | n0009 | 126.84 | 2795745 | 5523855 |

… (17,985 more rows in the original file)

## nodes.csv

[Open the file](inputs/nodes.csv) · CSV table, 112 KB

| node | class | region | site | owner | access | validator | runs | host\_r1 | host\_r2\_r3 |
|---|---|---|---|---|---|---|---|---|---|
| n0001 | office | MIDL | member office | Congaree Sandhills EMC | business fibre/cable, static IP |   | R1 R2 R3 | h04 | h07 |
| n0002 | gateway | CLT | substation | Catfish Branch Electric | LTE CGNAT - Blue Ridge Mobile |   | R1 R2 R3 | h04 | h08 |
| n0003 | gateway | MIDL | substation | Wateree Pines Electric | LTE CGNAT - Blue Ridge Mobile |   | R1 R2 R3 | h08 | h10 |
| n0004 | office | EAST | member office | Tar Landing EMC | business fibre/cable, static IP |   | R1 R2 R3 | h06 | h13 |
| n0005 | gateway | TRI | substation | Eno-Flat River EMC | LTE CGNAT - Palmetto Cellular |   | R1 R2 R3 | h10 | h10 |
| n0006 | gateway | TRI | substation | Haw Crossing Electric | LTE CGNAT - Blue Ridge Mobile |   | R1 R2 R3 | h08 | h02 |
| n0007 | office | EAST | member office | Coharie Plains Electric | business fibre/cable, static IP |   | R1 R2 R3 | h02 | h03 |
| n0008 | office | EAST | member office | Tar Landing EMC | business fibre/cable, static IP |   | R1 R2 R3 | h07 | h10 |
| n0009 | office | EAST | member office | Coharie Plains Electric | business fibre/cable, static IP |   | R1 R2 R3 | h01 | h04 |
| n0010 | office | EAST | member office | Neuse Bottoms Electric | business fibre/cable, static IP |   | R1 R2 R3 | h04 | h06 |
| n0011 | office | CLT | member office | Lilesville-Anson EMC | business fibre/cable, static IP |   | R1 R2 R3 | h06 | h13 |
| n0012 | core | TRI | RDU1 | Uwharrie GX | colo 1G | Y | R1 R2 R3 | h02 | h01 |
| n0013 | gateway | UPST | substation | Enoree Valley EMC | LTE CGNAT - Palmetto Cellular |   | R1 R2 R3 | h05 | h10 |
| n0014 | gateway | CLT | substation | Lilesville-Anson EMC | LTE CGNAT - Blue Ridge Mobile |   | R1 R2 R3 | h07 | h18 |
| n0015 | gateway | UPST | substation | Brushy Fork EMC | LTE CGNAT - Blue Ridge Mobile |   | R1 R2 R3 | h06 | h17 |
| n0016 | office | EAST | member office | Neuse Bottoms Electric | business fibre/cable, static IP |   | R1 R2 R3 | h02 | h07 |
| n0017 | gateway | TRI | substation | Eno-Flat River EMC | LTE CGNAT - Blue Ridge Mobile |   | R1 R2 R3 | h04 | h10 |
| n0018 | office | EAST | member office | Coharie Plains Electric | business fibre/cable, static IP |   | R1 R2 R3 | h03 | h12 |
| n0019 | gateway | EAST | substation | Neuse Bottoms Electric | LTE CGNAT - Blue Ridge Mobile |   | R1 R2 R3 | h01 | h20 |
| n0020 | office | UPST | member office | Enoree Valley EMC | business fibre/cable, static IP |   | R1 R2 R3 | h06 | h17 |
| n0021 | gateway | UPST | substation | Pacolet Ridge Electric | LTE CGNAT - Blue Ridge Mobile |   | R1 R2 R3 | h09 | h19 |
| n0022 | core | CLT | CLT1 | Uwharrie GX | colo 1G | Y | R1 R2 R3 | h06 | h20 |
| n0023 | gateway | EAST | substation | Neuse Bottoms Electric | LTE CGNAT - Blue Ridge Mobile |   | R1 R2 R3 | h10 | h11 |
| n0024 | office | EAST | member office | Tar Landing EMC | business fibre/cable, static IP |   | R1 R2 R3 | h07 | h16 |
| n0025 | gateway | UPST | substation | Enoree Valley EMC | LTE CGNAT - Palmetto Cellular |   | R1 R2 R3 | h03 | h20 |
| n0026 | gateway | UPST | substation | Pacolet Ridge Electric | LTE CGNAT - Blue Ridge Mobile |   | R1 R2 R3 | h02 | h05 |
| n0027 | gateway | CLT | substation | Catfish Branch Electric | LTE CGNAT - Blue Ridge Mobile |   | R1 R2 R3 | h10 | h19 |
| n0028 | gateway | CLT | substation | Catfish Branch Electric | LTE CGNAT - Blue Ridge Mobile |   | R1 R2 R3 | h04 | h10 |
| n0029 | gateway | EAST | substation | Neuse Bottoms Electric | LTE CGNAT - Blue Ridge Mobile |   | R1 R2 R3 | h01 | h09 |
| n0030 | core | CLT | CLT1 | Uwharrie GX | colo 1G | Y | R1 R2 R3 | h09 | h05 |
| n0031 | gateway | CLT | substation | Lilesville-Anson EMC | LTE CGNAT - Blue Ridge Mobile |   | R1 R2 R3 | h03 | h16 |
| n0032 | gateway | CLT | substation | Catfish Branch Electric | LTE CGNAT - Blue Ridge Mobile |   | R1 R2 R3 | h07 | h18 |
| n0033 | office | CLT | member office | Lilesville-Anson EMC | business fibre/cable, static IP |   | R1 R2 R3 | h05 | h18 |
| n0034 | office | EAST | member office | Neuse Bottoms Electric | business fibre/cable, static IP |   | R1 R2 R3 | h04 | h11 |
| n0035 | gateway | MIDL | substation | Congaree Sandhills EMC | LTE CGNAT - Blue Ridge Mobile |   | R1 R2 R3 | h04 | h16 |
| n0036 | office | CLT | member office | Lilesville-Anson EMC | business fibre/cable, static IP |   | R1 R2 R3 | h05 | h14 |
| n0037 | core | CLT | CLT1 | Uwharrie GX | colo 1G | Y | R1 R2 R3 | h07 | h20 |
| n0038 | gateway | UPST | substation | Pacolet Ridge Electric | LTE CGNAT - Palmetto Cellular |   | R1 R2 R3 | h05 | h20 |
| n0039 | gateway | CLT | substation | Lilesville-Anson EMC | LTE CGNAT - Blue Ridge Mobile |   | R1 R2 R3 | h07 | h06 |
| n0040 | office | UPST | member office | Enoree Valley EMC | business fibre/cable, static IP |   | R1 R2 R3 | h10 | h11 |
| n0041 | gateway | UPST | substation | Enoree Valley EMC | LTE CGNAT - Blue Ridge Mobile |   | R1 R2 R3 | h09 | h04 |
| n0042 | gateway | EAST | substation | Tar Landing EMC | LTE CGNAT - Blue Ridge Mobile |   | R1 R2 R3 | h07 | h07 |
| n0043 | office | UPST | member office | Enoree Valley EMC | business fibre/cable, static IP |   | R1 R2 R3 | h09 | h02 |
| n0044 | gateway | TRI | substation | Haw Crossing Electric | LTE CGNAT - Palmetto Cellular |   | R1 R2 R3 | h02 | h20 |
| n0045 | office | EAST | member office | Coharie Plains Electric | business fibre/cable, static IP |   | R1 R2 R3 | h07 | h13 |
| n0046 | office | MIDL | member office | Congaree Sandhills EMC | business fibre/cable, static IP |   | R1 R2 R3 | h09 | h18 |
| n0047 | gateway | UPST | substation | Enoree Valley EMC | LTE CGNAT - Blue Ridge Mobile |   | R1 R2 R3 | h08 | h09 |
| n0048 | gateway | MIDL | substation | Congaree Sandhills EMC | LTE CGNAT - Blue Ridge Mobile |   | R1 R2 R3 | h01 | h12 |
| n0049 | office | CLT | member office | Catfish Branch Electric | business fibre/cable, static IP |   | R1 R2 R3 | h04 | h10 |
| n0050 | office | CLT | member office | Catfish Branch Electric | business fibre/cable, static IP |   | R1 R2 R3 | h01 | h02 |
| n0051 | office | CLT | member office | Dutch Buffalo EMC | business fibre/cable, static IP |   | R1 R2 R3 | h07 | h08 |
| n0052 | office | CLT | member office | Catfish Branch Electric | business fibre/cable, static IP |   | R1 R2 R3 | h03 | h03 |
| n0053 | office | UPST | member office | Brushy Fork EMC | business fibre/cable, static IP |   | R1 R2 R3 | h06 | h14 |
| n0054 | office | EAST | member office | Neuse Bottoms Electric | business fibre/cable, static IP |   | R1 R2 R3 | h03 | h14 |
| n0055 | gateway | UPST | substation | Enoree Valley EMC | LTE CGNAT - Blue Ridge Mobile |   | R1 R2 R3 | h02 | h07 |
| n0056 | office | EAST | member office | Neuse Bottoms Electric | business fibre/cable, static IP |   | R1 R2 R3 | h02 | h07 |
| n0057 | office | UPST | member office | Enoree Valley EMC | business fibre/cable, static IP |   | R1 R2 R3 | h09 | h20 |
| n0058 | office | MIDL | member office | Wateree Pines Electric | business fibre/cable, static IP |   | R1 R2 R3 | h08 | h15 |
| n0059 | office | UPST | member office | Pacolet Ridge Electric | business fibre/cable, static IP |   | R1 R2 R3 | h02 | h20 |

… (1,141 more rows in the original file)

## onboarding\_schedule\_rev6.xlsx

[Open the file](inputs/onboarding_schedule_rev6.xlsx) · Excel workbook, 13 KB

**Sheet: Schedule**

| Gateway onboarding schedule, rev 6 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| L. Shaw, Field Connectivity. Updated 8 Sep 2026. Counts are nodes added in each wave. |   |   |   |   |   |   |
| Wave | Go-live | Member cooperative | Office nodes | Gateways | Install contractor | Notes |
| 1 | 5 Oct 2026 | Eno-Flat River EMC | 2 | 28 | Yadkin Line &amp; Meter |   |
| 1 | 5 Oct 2026 | Tar Landing EMC | 3 | 14 | Member crew |   |
| 1 | 5 Oct 2026 | Congaree Sandhills EMC | 3 | 24 | Yadkin Line &amp; Meter |   |
| 1 | 5 Oct 2026 | Coharie Plains Electric | 4 | 13 | Foothills Field Services | Site survey open on 3 substations |
| 1 | 5 Oct 2026 | Haw Crossing Electric | 4 | 11 | Yadkin Line &amp; Meter | Antenna kit on back order, due the week before |
| 1 | 5 Oct 2026 | Brushy Fork EMC | 2 | 30 | Foothills Field Services |   |
| 1 | 5 Oct 2026 | Enoree Valley EMC | 2 | 15 | Yadkin Line &amp; Meter | Site survey open on 3 substations |
| 1 | 5 Oct 2026 | Pacolet Ridge Electric | 2 | 14 | Yadkin Line &amp; Meter | Antenna kit on back order, due the week before |
| 1 | 5 Oct 2026 | Catfish Branch Electric | 4 | 32 | Foothills Field Services |   |
| 1 | 5 Oct 2026 | Dutch Buffalo EMC | 3 | 29 | Member crew | Antenna kit on back order, due the week before |
| 1 | 5 Oct 2026 | Wateree Pines Electric | 1 | 16 | Yadkin Line &amp; Meter | Site survey open on 3 substations |
| 2 | 26 Oct 2026 | Coharie Plains Electric | 2 | 15 | Foothills Field Services |   |
| 2 | 26 Oct 2026 | Tar Landing EMC | 5 | 16 | Foothills Field Services | SCADA change window Tuesdays only |
| 2 | 26 Oct 2026 | Enoree Valley EMC | 2 | 21 | Yadkin Line &amp; Meter | Antenna kit on back order, due the week before |
| 2 | 26 Oct 2026 | Dutch Buffalo EMC | 4 | 45 | Foothills Field Services |   |
| 2 | 26 Oct 2026 | Lilesville-Anson EMC | 3 | 21 | Foothills Field Services |   |
| 2 | 26 Oct 2026 | Congaree Sandhills EMC | 1 | 38 | Yadkin Line &amp; Meter | Antenna kit on back order, due the week before |
| 2 | 26 Oct 2026 | Haw Crossing Electric | 3 | 43 | Member crew | Antenna kit on back order, due the week before |
| 2 | 26 Oct 2026 | Wateree Pines Electric | 2 | 44 | Yadkin Line &amp; Meter | Antenna kit on back order, due the week before |
| 2 | 26 Oct 2026 | Catfish Branch Electric | 2 | 25 | Foothills Field Services |   |
| 3 | 16 Nov 2026 | Catfish Branch Electric | 2 | 40 | Yadkin Line &amp; Meter |   |
| 3 | 16 Nov 2026 | Tar Landing EMC | 2 | 15 | Foothills Field Services | Site survey open on 3 substations |
| 3 | 16 Nov 2026 | Wateree Pines Electric | 4 | 28 | Yadkin Line &amp; Meter | SCADA change window Tuesdays only |
| 3 | 16 Nov 2026 | Coharie Plains Electric | 3 | 38 | Member crew |   |
| 3 | 16 Nov 2026 | Rocky Face Electric | 2 | 16 | Member crew | SCADA change window Tuesdays only |
| 3 | 16 Nov 2026 | Lilesville-Anson EMC | 1 | 34 | Foothills Field Services | Antenna kit on back order, due the week before |
| 3 | 16 Nov 2026 | Dutch Buffalo EMC | 2 | 40 | Foothills Field Services | Site survey open on 3 substations |
| 3 | 16 Nov 2026 | Congaree Sandhills EMC | 3 | 31 | Foothills Field Services | SCADA change window Tuesdays only |
| 3 | 16 Nov 2026 | Enoree Valley EMC | 2 | 35 | Foothills Field Services |   |
| 3 | 16 Nov 2026 | Haw Crossing Electric | 2 | 16 | Yadkin Line &amp; Meter | Office moving in November, confirm address |
| 3 | 16 Nov 2026 | Neuse Bottoms Electric | 1 | 25 | Member crew |   |
| 4 | 7 Dec 2026 | Wateree Pines Electric | 3 | 32 | Member crew | Site survey open on 3 substations |
| 4 | 7 Dec 2026 | Enoree Valley EMC | 2 | 40 | Foothills Field Services | Site survey open on 3 substations |
| 4 | 7 Dec 2026 | Coharie Plains Electric | 3 | 53 | Foothills Field Services | Site survey open on 3 substations |
| 4 | 7 Dec 2026 | Lilesville-Anson EMC | 3 | 49 | Member crew | Antenna kit on back order, due the week before |
| 4 | 7 Dec 2026 | Catfish Branch Electric | 2 | 32 | Foothills Field Services | Site survey open on 3 substations |
| 4 | 7 Dec 2026 | Rocky Face Electric | 2 | 60 | Member crew | Antenna kit on back order, due the week before |
| 4 | 7 Dec 2026 | Tar Landing EMC | 2 | 46 | Member crew | Office moving in November, confirm address |
| 4 | 7 Dec 2026 | Haw Crossing Electric | 1 | 43 | Foothills Field Services |   |
| 4 | 7 Dec 2026 | Pacolet Ridge Electric | 2 | 19 | Member crew | SCADA change window Tuesdays only |
| 5 | 11 Jan 2027 | Coharie Plains Electric | 2 | 55 | Yadkin Line &amp; Meter |   |
| 5 | 11 Jan 2027 | Dutch Buffalo EMC | 2 | 23 | Yadkin Line &amp; Meter | Antenna kit on back order, due the week before |
| 5 | 11 Jan 2027 | Haw Crossing Electric | 2 | 29 | Yadkin Line &amp; Meter | SCADA change window Tuesdays only |
| 5 | 11 Jan 2027 | Lilesville-Anson EMC | 1 | 42 | Yadkin Line &amp; Meter |   |
| 5 | 11 Jan 2027 | Congaree Sandhills EMC | 2 | 51 | Yadkin Line &amp; Meter | Office moving in November, confirm address |
| 5 | 11 Jan 2027 | Wateree Pines Electric | 2 | 31 | Foothills Field Services | Antenna kit on back order, due the week before |
| 5 | 11 Jan 2027 | Neuse Bottoms Electric | 1 | 52 | Foothills Field Services |   |
| 5 | 11 Jan 2027 | Pacolet Ridge Electric | 1 | 50 | Member crew |   |
| 5 | 11 Jan 2027 | Eno-Flat River EMC | 1 | 22 | Yadkin Line &amp; Meter | Antenna kit on back order, due the week before |
| 5 | 11 Jan 2027 | Enoree Valley EMC | 1 | 42 | Yadkin Line &amp; Meter | Antenna kit on back order, due the week before |
| 5 | 11 Jan 2027 | Rocky Face Electric | 1 | 31 | Foothills Field Services | Site survey open on 3 substations |

**Sheet: Network size**

| Step | Go-live | core added | office added | gateway added | core | office | gateway | Total nodes |
|---|---|---|---|---|---|---|---|---|
| In service 31 Aug 2026 |   |   |   |   | 64 | 330 | 246 | 640 |
| Wave 1 | 5 Oct 2026 | 4 | 30 | 226 | 68 | 360 | 472 | 900 |
| Wave 2 | 26 Oct 2026 | 8 | 24 | 268 | 76 | 384 | 740 | 1200 |
| Wave 3 | 16 Nov 2026 | 8 | 24 | 318 | 84 | 408 | 1058 | 1550 |
| Wave 4 | 7 Dec 2026 | 6 | 20 | 374 | 90 | 428 | 1432 | 1950 |
| Wave 5 | 11 Jan 2027 | 6 | 16 | 428 | 96 | 444 | 1860 | 2400 |

**Sheet: Core sites**

| Site | Location | In service 31 Aug | of which validators | Added waves 1-5 | Planned total | Comment |
|---|---|---|---|---|---|---|
| CLT1 | Charlotte, Tryon St | 41 | 13 | 32 | 73 | Spare rack space and power already paid for, so all new core nodes go here |
| RDU1 | Morrisville | 14 | 5 | 0 | 14 | Two half racks free, quote expires 30 Sep |
| GSP1 | Greer | 9 | 3 | 0 | 9 | One half rack free |

**Sheet: Connectivity**

| Item | Blue Ridge Mobile | Palmetto Cellular |
|---|---|---|
| Share of gateways | 0.78 | 0.22 |
| Addressing | Carrier-grade NAT, private address | Carrier-grade NAT, private address |
| Static public IP option | Not offered on this plan | \$9.00 per SIM per month, 90-day lead time |
| Plan to 30 Sep 2026 | 50 GB pooled per SIM | 50 GB pooled per SIM |
| Plan from 1 Oct 2026 | 28 GB pooled per SIM per month | 28 GB pooled per SIM per month |
| Counting | Total data, pooled over all active SIMs | Total data, pooled over all active SIMs |
| Overage from 1 Oct | \$4.50 per GB | \$4.50 per GB |
| Contract ref | BRM-IOT-20817 | PC-M2M-4471 |

## shape\_host.sh

[Open the file](inputs/shape_host.sh) · shell script, 3 KB

```
#!/usr/bin/env bash
# shape_host.sh - WAN emulation for the gossip testbed. Run once per host, before compose up finishes.
# usage: shape_host.sh <run> ; reads /etc/nt/nodes.csv
# Link profile: June 2026 field survey (one-way ms, uplink), L. Shaw
# v1.4  2026-08-27  ccruz
set -euo pipefail
RUN=$1; UP=eth0; IFB=ifb0; BR=br-gossip
REGIONS=(CLT TRI EAST UPST MIDL)

declare -A ACC=([core]=1 [office]=7 [gateway]=45)            # access delay, ms one way
declare -A RATE=([core]=1gbit [office]=20mbit [gateway]=5mbit) # uplink
declare -A D                                                  # region to region, ms one way
#        CLT TRI EAST UPST MIDL
D[CLT]="2 6 9 5 6"
D[TRI]="6 2 5 10 10"
D[EAST]="9 5 3 14 12"
D[UPST]="5 10 14 2 7"
D[MIDL]="6 10 12 7 2"

# container network: every container gets 10.60.<host>.<n>/16 on $BR, $UP is the uplink member
docker network inspect $BR >/dev/null 2>&1 || \
  docker network create -d bridge --subnet 10.60.0.0/16 -o com.docker.network.bridge.name=$BR $BR
ip link set $UP master $BR
modprobe ifb numifbs=1; ip link set $IFB up
sysctl -qw net.bridge.bridge-nf-call-iptables=1

tc qdisc del dev $UP root 2>/dev/null || true
tc qdisc del dev $IFB root 2>/dev/null || true
tc qdisc add dev $UP root handle 1: htb default 1
tc qdisc add dev $UP handle ffff: ingress
tc filter add dev $UP parent ffff: protocol ip u32 match u32 0 0 action mirred egress redirect dev $IFB
tc qdisc add dev $IFB root handle 2: htb default 1

n=10
while IFS=, read -r node class region ip; do
  # sender side: uplink rate, own access delay + region delay
  tc class add dev $UP parent 1: classid 1:$n htb rate ${RATE[$class]}
  tc qdisc add dev $UP parent 1:$n handle $n: prio bands 5
  read -ra row <<< "${D[$region]}"
  for r in "${!REGIONS[@]}"; do
    ms=$(( ACC[$class] + row[r] ))
    tc qdisc add dev $UP parent $n:$((r+1)) netem delay ${ms}ms 1ms distribution normal limit 20000
    tc filter add dev $UP parent $n: protocol ip basic match "ipset(region_${REGIONS[$r]} dst)" flowid $n:$((r+1))
  done
  tc filter add dev $UP parent 1: protocol ip u32 match ip src $ip/32 flowid 1:$n
  # receiver side: own access delay
  tc class add dev $IFB parent 2: classid 2:$n htb rate 1gbit
  tc qdisc add dev $IFB parent 2:$n netem delay ${ACC[$class]}ms limit 20000
  tc filter add dev $IFB parent 2: protocol ip u32 match ip dst $ip/32 flowid 2:$n
  # LTE gateways sit behind carrier NAT
  if [[ $class == gateway ]]; then
    iptables -A FORWARD -m physdev --physdev-in $UP -d $ip -m conntrack --ctstate NEW -j DROP
  fi
  n=$((n+1))
done < <(nt-nodes --run "$RUN" --host "$(hostname -s)")

echo "$((n-10)) containers attached to $BR, qdisc installed on $UP/$IFB, cgnat rules $(iptables -S FORWARD | grep -c physdev) ok"
```

## trace\_r2.csv

[Open the file](inputs/trace_r2.csv) · CSV table, 422 KB

| run | block | node | first\_from | recv\_ms | via |
|---|---|---|---|---|---|
| R2 | b025 | n0001 | n0315 | 1128 | mesh |
| R2 | b025 | n0002 | n0695 | 796 | mesh |
| R2 | b025 | n0003 | n0658 | 745 | mesh |
| R2 | b025 | n0004 | n0939 | 858 | mesh |
| R2 | b025 | n0005 | n1023 | 663 | mesh |
| R2 | b025 | n0006 | n0143 | 813 | mesh |
| R2 | b025 | n0007 | n0710 | 951 | mesh |
| R2 | b025 | n0008 | n0894 | 843 | mesh |
| R2 | b025 | n0009 | n0338 | 754 | mesh |
| R2 | b025 | n0010 | n0564 | 792 | mesh |
| R2 | b025 | n0011 | n0517 | 839 | mesh |
| R2 | b025 | n0012 | n1101 | 559 | mesh |
| R2 | b025 | n0013 | n0226 | 778 | mesh |
| R2 | b025 | n0014 | n0060 | 557 | mesh |
| R2 | b025 | n0015 | n0388 | 743 | mesh |
| R2 | b025 | n0016 | n0504 | 1179 | mesh |
| R2 | b025 | n0017 | n1023 | 663 | mesh |
| R2 | b025 | n0018 | n0142 | 1399 | iwant |
| R2 | b025 | n0019 | n0317 | 791 | mesh |
| R2 | b025 | n0020 | n0911 | 601 | mesh |
| R2 | b025 | n0021 | n0579 | 851 | mesh |
| R2 | b025 | n0022 | n0340 | 774 | mesh |
| R2 | b025 | n0023 | n0127 | 529 | mesh |
| R2 | b025 | n0024 | n1117 | 147 | mesh |
| R2 | b025 | n0025 | n0500 | 644 | mesh |
| R2 | b025 | n0026 | n1114 | 540 | mesh |
| R2 | b025 | n0027 | n0643 | 843 | mesh |
| R2 | b025 | n0028 | n0005 | 736 | mesh |
| R2 | b025 | n0029 | n0378 | 639 | mesh |
| R2 | b025 | n0030 | n0409 | 534 | mesh |
| R2 | b025 | n0031 | n0261 | 124 | mesh |
| R2 | b025 | n0032 | n0233 | 692 | mesh |
| R2 | b025 | n0033 | n0626 | 626 | mesh |
| R2 | b025 | n0034 | n0147 | 796 | mesh |
| R2 | b025 | n0035 | n0261 | 124 | mesh |
| R2 | b025 | n0036 | n1093 | 626 | mesh |
| R2 | b025 | n0037 | n0022 | 790 | mesh |
| R2 | b025 | n0038 | n0803 | 715 | mesh |
| R2 | b025 | n0039 | n0513 | 724 | mesh |
| R2 | b025 | n0040 | n0588 | 572 | mesh |
| R2 | b025 | n0041 | n0729 | 758 | mesh |
| R2 | b025 | n0042 | n0244 | 1417 | mesh |
| R2 | b025 | n0043 | n0064 | 817 | mesh |
| R2 | b025 | n0044 | n0022 | 790 | mesh |
| R2 | b025 | n0045 | n0655 | 636 | mesh |
| R2 | b025 | n0046 | n0144 | 763 | mesh |
| R2 | b025 | n0047 | n1187 | 821 | mesh |
| R2 | b025 | n0048 | n0406 | 1241 | mesh |
| R2 | b025 | n0049 | n0061 | 839 | mesh |
| R2 | b025 | n0050 | n1200 | 807 | mesh |
| R2 | b025 | n0051 | n0281 | 847 | mesh |
| R2 | b025 | n0052 | n0843 | 693 | mesh |
| R2 | b025 | n0053 | n0941 | 694 | mesh |
| R2 | b025 | n0054 | n0464 | 735 | mesh |
| R2 | b025 | n0055 | n0382 | 1200 | mesh |
| R2 | b025 | n0056 | n0532 | 1381 | mesh |
| R2 | b025 | n0057 | n0382 | 833 | mesh |
| R2 | b025 | n0058 | n0901 | 671 | iwant |
| R2 | b025 | n0059 | n0038 | 816 | mesh |

… (14,326 more rows in the original file)

## uledger.yaml

[Open the file](inputs/uledger.yaml) · YAML, 1 KB

```
# uledgerd 3.8.2 - fleet config, all nodes
# git 7c1e0f  2026-06-30  ccruz
# Deployed: production (all classes), NT-26-04 R1-R3

network:
  id: uwharrie-interval-ledger
  topic: /uledger/block/2
  transport: tcp
  slot_seconds: 30
  block_max_bytes: 131072

consensus:
  engine: bft
  validators: 21            # fixed set, core class only
  vote_timer_ms: 1200       # from proposer publish

connections:
  max_peers: 50             # inbound + outbound
  target_outbound: 12
  dial_timeout_s: 10
  discovery: kad-dht

gossip:                     # gossipsub v1.1
  D: 6
  D_low: 5
  D_high: 12
  D_out: 2
  D_lazy: 6
  gossip_factor: 0.25
  heartbeat_ms: 1000
  history_length: 5
  history_gossip: 3
  prune_backoff_s: 60
  flood_publish: false
  validate_before_forward: true
  peer_score:
    enabled: true
    first_message_deliveries_weight: 1.0
    mesh_message_deliveries_weight: -0.5
    ip_colocation_weight: 0     # off since 3.6, co-op offices share egress IPs

# Values set here replace the ones above for that node class.
# Any key under connections: or gossip: may be given. Unknown keys stop the daemon.
class_overrides:
  core: {}
  office: {}
  gateway: {}
```
