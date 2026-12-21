# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## change\_record.docx

[Open the file](output/change_record.docx) · Word document, 42 KB

Waybill network: all 32 nodes to Cordage 5.2.1, and the Juniper milestone. Wednesday 17 to Sunday 28 June 2026. Raised by George King, 9 June 2026. Assigned to Network Engineering.

- **Juniper arrives on Friday 26 June, not Tuesday 30 June** as members were told on 1 June. It cannot come before 15:06 UTC (09:06 in Salt Lake City). We expect it at about 20:00 UTC (14:00).

- **30 of the 32 nodes will be on 5.2.1 by 10:00 UTC on Thursday 25 June.** The other two belong to Fletes Sierra Madre. Their only window is Sunday 28 June, after Juniper. They are shut down cleanly on Friday morning and moved on Sunday.

- **Blocks keep coming throughout,** and up to Juniper and after it the network can still lose any one building. At Juniper that depends on every other validator having been moved on time. Section 4 says what happens if one has not.

#### 1 When Juniper arrives

Juniper is block 8,736,000; the council set it and it does not move. At 00:00 UTC on 17 June the chain will be at about block 8,531,208. It makes a block every 5 seconds up to block 8,640,000 (108,792 blocks, to 07:06 UTC on Tuesday 23 June). From there the network’s own settings make it one every 3 seconds (96,000 blocks, 80 hours). That gives **15:06 UTC on Friday 26 June** if no block is late. While a validator is out, its turn costs the chain about 10 seconds, so the planned work delays Juniper by about five hours. More outages would make it later, never earlier: one validator down from 19 June onwards would move it to Sunday afternoon. The 1 June notice carried the pace of early June forward and missed the change to 3 seconds.

#### 2 Order of work, and why blocks keep coming

The network has four kinds of node: validators sign blocks, bootnodes help nodes find each other, read nodes answer members’ queries, and archives hold the full history. A booking is the time reserved to change one node and, if need be, undo it.

At least two thirds of the validators in the set must sign each block. The set has 14 members today, but one is Scioto Valley’s, which left on 31 March and is switched off. With 14, ten must sign. Thirteen do, and three of those are in one Salt Lake City building (1350 South Pioneer Road: two of ours, and Uinta’s in suite 220). Lose that building and exactly ten are left, so no validator anywhere else could be taken out. **The first step is therefore to vote Scioto Valley’s out,** as council Resolution 2026-07 directed on 14 April. With 13 in the set, nine must sign: one validator out and the Salt Lake City building lost still leaves nine. So validators go one at a time. The exception is one in the Salt Lake City building, which can share time with one elsewhere, because the worst loss is then the same four. This happens on 17 and 25 June. No signing validator is booked during the settlement run.

| **UTC date**    | **What is done (most of it is late the evening before, local time)**                                                                                                                                                                       |
|-----------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Wed 17 June** | From 00:00: vote Scioto Valley’s validator out, put the right settings file on three nodes, pull software to all nodes. From 05:30: first GBIX validator and first read node (Salt Lake City); Prairie Link validator, first of two steps. |
| **Thu 18 June** | First bootnode (Salt Lake City), first archive (Denver). The new release then has to run 48 hours on the first node of each kind before a second is touched.                                                                               |
| **Fri 19 June** | Both Denver validators, one after the other. One read node each in Salt Lake City and Denver.                                                                                                                                              |
| **Sun 21 June** | All three Sawtooth nodes, all four Bluff City nodes. Reno: the spare is moved, then takes over signing.                                                                                                                                    |
| **Tue 23 June** | Sonoran: one validator and the read node. Kaw Valley: bootnode and read node. GBIX: second Salt Lake City validator, second Denver read node.                                                                                              |
| **Wed 24 June** | Both Prairie Link nodes. GBIX: the former Reno signer (now the spare), Denver bootnode, Salt Lake City archive.                                                                                                                            |
| **Thu 25 June** | Kaw Valley, Uinta and second Sonoran validators, done by 10:00. Go/no-go check at 12:05. No bookings from 15:06 until Juniper.                                                                                                             |
| **Fri 26 June** | Fletes nodes shut down by 12:05. **Juniper from 15:06, expected about 20:00.**                                                                                                                                                             |
| **Sun 28 June** | Both Fletes nodes moved, 06:00 to 09:05. Final check of all 32 nodes at 12:00.                                                                                                                                                             |

Two of the three bootnodes are always up. Read nodes are taken out so that at least half of each pool keeps serving; the single-node pools (Sonoran, Prairie Link, Fletes) have their reads sent to another pool first. Each change is watched, and time is kept in the same booking to undo it.

#### 3 Every member’s nodes when Juniper arrives

| **Member**              | **Nodes**                                           | **When they are moved (site local time, booked hours)**                                                                            | **Reserve hours, used only if the first try fails**                                        | **State at Juniper**                                                                                   |
|-------------------------|-----------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------|
| **GBIX**                | 6 validators, 2 bootnodes, 4 read nodes, 2 archives | Salt Lake City, Denver: nights of 16, 17, 18, 22 and 23 June. Reno: Sat 20 June 22:00 to Sun 01:55; Tue 23 June 23:10 to Wed 01:25 | Same nights, and the night of 24 June                                                      | All on 5.2.1. Reno signs from the second machine of its pair                                           |
| **Uinta**               | 1 validator                                         | Wed 24 June 23:30 to Thu 01:45                                                                                                     | None                                                                                       | On 5.2.1, signing                                                                                      |
| **Sawtooth**            | 2 validators, 1 read node                           | Sat 20 June 21:00 to Sun 00:55                                                                                                     | Tue 23 June 21:00 to 23:25; none for the first validator                                   | On 5.2.1. The second validator is not in the set and does not sign; the council decides on 14 July     |
| **Bluff City**          | 1 validator, 2 read nodes, 1 archive                | Sun 21 June 01:00 to 05:50                                                                                                         | Sun 21 June 04:35 to 06:55; none for the read nodes                                        | On 5.2.1, signing and serving                                                                          |
| **Sonoran**             | 2 validators, 1 read node                           | Mon 22 June 23:00 to Tue 02:15; Thu 25 June 00:45 to 03:00                                                                         | Wed 24 June 23:00 to Thu 01:25, read node only                                             | On 5.2.1, signing and serving                                                                          |
| **Kaw Valley**          | 1 validator, 1 bootnode, 1 read node                | Tue 23 June 00:00 to 02:20; Thu 25 June 00:30 to 02:40                                                                             | Thu 25 June 00:00 to 02:20; none for the validator                                         | On 5.2.1, signing and serving                                                                          |
| **Prairie Link**        | 1 validator, 1 read node                            | Wed 17 June 01:20 to 04:00; Wed 24 June 00:05 to 04:00                                                                             | Thu 18 June 00:00 to 02:40 (validator, first step); Thu 25 June 00:05 to 02:40 (read node) | On 5.2.1, signing and serving                                                                          |
| **Fletes Sierra Madre** | 1 validator, 1 read node                            | **Off from Fri 26 June: read node 05:55, validator 06:00.** Moved Sun 28 June: validator 00:00 to 02:15, read node 00:30 to 03:05  | Sun 28 June 02:20 to 05:45                                                                 | **Both switched off.** Reads are answered from Kansas City and Memphis. The validator stays in the set |

#### 4 What must be true for us to go through Juniper

Juniper comes when the block is reached; we cannot hold it. We check the following at 12:05 UTC (06:05 in Salt Lake City) on Thursday 25 June and again at 12:30 UTC on Friday, after the Fletes nodes are down:

- Twelve validators, all except Fletes, are on 5.2.1, signing, and hold the settings file with block 8,736,000. Twelve less the worst building is nine, which is exactly what is needed.

- No node is running the old release. An old node that meets a Juniper block is spoiled and must be rebuilt from the first block (about 31 hours; far longer in Apodaca, where the link is 6 Mbps).

- At least two bootnodes are on 5.2.1 and the set is 13.

**If one more validator is not ready,** eleven still sign and blocks still come, but losing the Salt Lake City building would stop them. That breaks rule 6.1, and nobody may waive it for planned work. You would be called at 06:05 on Thursday. The old node is shut down before Juniper, the matter is run as an incident, and the node is moved in its site’s first window afterwards. **If four more are not ready the chain stops at Juniper.** The controller never shuts down a validator if fewer than nine would be left signing; that is for the Duty Lead.

#### 5 If a node fails

**Before Juniper.** The controller puts back the copy taken just before the change and restarts the old release, inside the same booking. If it was a validator, no other validator is started until the Duty Lead, Austin Bishop, releases the hold. If a validator cannot be brought back at all, no validator outside Salt Lake City can be taken out until it is repaired. The node is tried again in a reserve booking; 23 are in the plan. A node still on the old release on Friday is shut down below the Juniper block and moved in its site’s next window. **Seven signing validators have no second chance before Juniper:** Sawtooth’s first, both Sonoran, Kaw Valley, Uinta, Prairie Link (its second step) and Reno (if the spare fails). The two Denver validators share one reserve. This is the largest risk that remains.

**After Juniper.** There is no way back to the old release. A node that fails is kept on 5.2.1 and restarted. If that does not help, its copy is put back, converted again and started on 5.2.1. It is never started on the old release, and a full rebuild is the last resort. A restart can be done at once; a conversion waits for the site’s window. Until the Fletes validator is back on Sunday, a second one failing would leave us in the position described in section 4. If the Fletes move fails on Sunday there is a second booking the same night. After that the next window is Sunday 26 July, and until then no other validator could be taken out for work.

#### 6 What cannot be done as the standard or the calendar asks

| **What**                                                                 | **Figures**                                                                                   | **What we are doing**                                                                                                                                                                  |
|--------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Fletes nodes cannot move before Juniper**                              | Window opens 06:00 UTC on 28 June; Juniper can come 38.9 hours earlier                        | Clean shutdown on Friday (rule 4.3), move on Sunday. Friday’s settlement run goes ahead with 12 of 13 validators                                                                       |
| **Prairie Link validator does not fit one booking**                      | Both conversions need 250 min (booked as 255); the window is 240                              | Two bookings, 160 and 235 min, on 17 and 24 June                                                                                                                                       |
| **Its first rollback copy cannot be kept until the change closes (5.1)** | 420 GB free less two 190 GB copies leaves 40; the conversion needs 57                         | The second copy replaces the first. The way back is then to 4.9.6, not 4.7.2                                                                                                           |
| **Second Sonoran validator has no room for its own copy**                | 61 GB free, copy is 188. The conversion alone needs 56.4, so 4.6 GB to spare on a shared disk | Copy goes to the regional bucket (195 min). We estimate the database grows 6 GB by 23 June, so **Sonoran must free 20 GB by 22 June.** If space is short the controller does not start |
| **Three nodes have the old settings file (Juniper at 8,900,000)**        | Bluff City validator and archive, one Denver read node. Due 30 April under Resolution 2026-08 | Replaced on 17 June; checked at each node’s restart                                                                                                                                    |
| **Booking lengths rest on sizes of 5 June**                              | Estimated growth of 2 to 4% adds up to 3 min to a booking                                     | Sizes read again on 16 June. A healthy node up to 3 min late is kept. A late failure could end up to 3 min after its booking                                                           |

**To do outside the plan.** Susan Ferguson: on signature, correct the 1 June notice and send each site its hours (we count the windows agreed by 8 June as the five days’ notice under 3.2); tell Aisha Perez in writing, before 26 June, when the read node is off; ask Sonoran for the disk space. Olivia Garcia: read sizes and free space again on 16 June. Austin Bishop: be on call for holds in every booking, and show the new Reno signer in the fleet register.

**State in which the network is left:** 32 nodes on 5.2.1, 13 validators signing, all pools serving normally. Rollback copies are kept until this change is closed.

**Approved:** George King, Director of Network Operations

Signature \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

## plan.csv

[Open the file](output/plan.csv) · CSV table, 34 KB

| booking | node | action | from\_release | to\_release | image\_digest | start\_utc | end\_utc | start\_local | end\_local | depends\_on | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S01 | fleet | check-fleet |   |   |   | 2026-06-17T00:00:00Z | 2026-06-17T00:01:00Z | Tue 2026-06-16 18:00 MDT | Tue 2026-06-16 18:01 MDT |   | All 32 nodes still as recorded on 5 June. Read only. |
| S02 | val-slc-01 | vote-remove:0x11a08e432851573ab364c71cd23d374792e907a7 |   |   |   | 2026-06-17T00:01:00Z | 2026-06-17T00:03:00Z | Tue 2026-06-16 18:01 MDT | Tue 2026-06-16 18:03 MDT |   | Resolution 2026-07. Eight votes of 14 carry it. No member validator is voted on. |
| S03 | val-slc-02 | vote-remove:0x11a08e432851573ab364c71cd23d374792e907a7 |   |   |   | 2026-06-17T00:01:00Z | 2026-06-17T00:03:00Z | Tue 2026-06-16 18:01 MDT | Tue 2026-06-16 18:03 MDT |   | Resolution 2026-07. Eight votes of 14 carry it. No member validator is voted on. |
| S04 | val-den-01 | vote-remove:0x11a08e432851573ab364c71cd23d374792e907a7 |   |   |   | 2026-06-17T00:01:00Z | 2026-06-17T00:03:00Z | Tue 2026-06-16 18:01 MDT | Tue 2026-06-16 18:03 MDT |   | Resolution 2026-07. Eight votes of 14 carry it. No member validator is voted on. |
| S05 | val-den-02 | vote-remove:0x11a08e432851573ab364c71cd23d374792e907a7 |   |   |   | 2026-06-17T00:01:00Z | 2026-06-17T00:03:00Z | Tue 2026-06-16 18:01 MDT | Tue 2026-06-16 18:03 MDT |   | Resolution 2026-07. Eight votes of 14 carry it. No member validator is voted on. |
| S06 | val-rno-01a | vote-remove:0x11a08e432851573ab364c71cd23d374792e907a7 |   |   |   | 2026-06-17T00:01:00Z | 2026-06-17T00:03:00Z | Tue 2026-06-16 17:01 PDT | Tue 2026-06-16 17:03 PDT |   | Resolution 2026-07. Eight votes of 14 carry it. No member validator is voted on. |
| S07 | val-uin-01 | vote-remove:0x11a08e432851573ab364c71cd23d374792e907a7 |   |   |   | 2026-06-17T00:01:00Z | 2026-06-17T00:03:00Z | Tue 2026-06-16 18:01 MDT | Tue 2026-06-16 18:03 MDT |   | Resolution 2026-07. Eight votes of 14 carry it. No member validator is voted on. |
| S08 | val-boi-01 | vote-remove:0x11a08e432851573ab364c71cd23d374792e907a7 |   |   |   | 2026-06-17T00:01:00Z | 2026-06-17T00:03:00Z | Tue 2026-06-16 18:01 MDT | Tue 2026-06-16 18:03 MDT |   | Resolution 2026-07. Eight votes of 14 carry it. No member validator is voted on. |
| S09 | val-phx-01 | vote-remove:0x11a08e432851573ab364c71cd23d374792e907a7 |   |   |   | 2026-06-17T00:01:00Z | 2026-06-17T00:03:00Z | Tue 2026-06-16 17:01 MST | Tue 2026-06-16 17:03 MST |   | Resolution 2026-07. Eight votes of 14 carry it. No member validator is voted on. |
| S10 | fleet | check-set:0x11a08e432851573ab364c71cd23d374792e907a7 |   |   |   | 2026-06-17T00:03:00Z | 2026-06-17T00:10:00Z | Tue 2026-06-16 18:03 MDT | Tue 2026-06-16 18:10 MDT |   | Set must be 13 before any booking: quorum drops from 10 to 9. No validator is taken out until this passes. |
| S11 | val-mem-01 | push-config:genesis.json |   |   |   | 2026-06-17T00:10:00Z | 2026-06-17T00:11:00Z | Tue 2026-06-16 19:10 CDT | Tue 2026-06-16 19:11 CDT |   | Node still holds the old file (juniperBlock 8900000). New file is read at the start inside its booking. |
| S12 | rpc-den-02 | push-config:genesis.json |   |   |   | 2026-06-17T00:10:00Z | 2026-06-17T00:11:00Z | Tue 2026-06-16 18:10 MDT | Tue 2026-06-16 18:11 MDT |   | Node still holds the old file (juniperBlock 8900000). New file is read at the start inside its booking. |
| S13 | arc-mem-01 | push-config:genesis.json |   |   |   | 2026-06-17T00:10:00Z | 2026-06-17T00:11:00Z | Tue 2026-06-16 19:10 CDT | Tue 2026-06-16 19:11 CDT |   | Node still holds the old file (juniperBlock 8900000). New file is read at the start inside its booking. |
| S14 | val-slc-01 | stage |   | 5.2.1 | sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca | 2026-06-17T00:11:00Z | 2026-06-17T00:12:00Z | Tue 2026-06-16 18:11 MDT | Tue 2026-06-16 18:12 MDT |   | Pull 1.9 GB, amd64. |
| S15 | val-slc-02 | stage |   | 5.2.1 | sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca | 2026-06-17T00:11:00Z | 2026-06-17T00:12:00Z | Tue 2026-06-16 18:11 MDT | Tue 2026-06-16 18:12 MDT |   | Pull 1.9 GB, amd64. |
| S16 | val-uin-01 | stage |   | 5.2.1 | sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca | 2026-06-17T00:11:00Z | 2026-06-17T00:12:00Z | Tue 2026-06-16 18:11 MDT | Tue 2026-06-16 18:12 MDT |   | Pull 1.9 GB, amd64. |
| S17 | val-den-01 | stage |   | 5.2.1 | sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca | 2026-06-17T00:11:00Z | 2026-06-17T00:12:00Z | Tue 2026-06-16 18:11 MDT | Tue 2026-06-16 18:12 MDT |   | Pull 1.9 GB, amd64. |
| S18 | val-den-02 | stage |   | 5.2.1 | sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca | 2026-06-17T00:11:00Z | 2026-06-17T00:12:00Z | Tue 2026-06-16 18:11 MDT | Tue 2026-06-16 18:12 MDT |   | Pull 1.9 GB, amd64. |
| S19 | val-rno-01a | stage |   | 5.2.1 | sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca | 2026-06-17T00:11:00Z | 2026-06-17T00:12:00Z | Tue 2026-06-16 17:11 PDT | Tue 2026-06-16 17:12 PDT |   | Pull 1.9 GB, amd64. |
| S20 | val-rno-01b | stage |   | 5.2.1 | sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca | 2026-06-17T00:11:00Z | 2026-06-17T00:12:00Z | Tue 2026-06-16 17:11 PDT | Tue 2026-06-16 17:12 PDT |   | Pull 1.9 GB, amd64. |
| S21 | val-boi-01 | stage |   | 5.2.1 | sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca | 2026-06-17T00:11:00Z | 2026-06-17T00:12:00Z | Tue 2026-06-16 18:11 MDT | Tue 2026-06-16 18:12 MDT |   | Pull 1.9 GB, amd64. |
| S22 | val-boi-02 | stage |   | 5.2.1 | sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca | 2026-06-17T00:11:00Z | 2026-06-17T00:12:00Z | Tue 2026-06-16 18:11 MDT | Tue 2026-06-16 18:12 MDT |   | Pull 1.9 GB, amd64. |
| S23 | val-phx-01 | stage |   | 5.2.1 | sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca | 2026-06-17T00:11:00Z | 2026-06-17T00:12:00Z | Tue 2026-06-16 17:11 MST | Tue 2026-06-16 17:12 MST |   | Pull 1.9 GB, amd64. |
| S24 | val-phx-02 | stage |   | 5.2.1 | sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca | 2026-06-17T00:11:00Z | 2026-06-17T00:12:00Z | Tue 2026-06-16 17:11 MST | Tue 2026-06-16 17:12 MST |   | Pull 1.9 GB, amd64. |
| S25 | val-mci-01 | stage |   | 5.2.1 | sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca | 2026-06-17T00:11:00Z | 2026-06-17T00:13:00Z | Tue 2026-06-16 19:11 CDT | Tue 2026-06-16 19:13 CDT |   | Pull 1.9 GB, amd64. |
| S26 | val-mem-01 | stage |   | 5.2.1 | sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca | 2026-06-17T00:11:00Z | 2026-06-17T00:12:00Z | Tue 2026-06-16 19:11 CDT | Tue 2026-06-16 19:12 CDT |   | Pull 1.9 GB, amd64. |
| S27 | val-yxe-01 | stage |   | 4.9.6 | sha256:3d81124bc0c6a9aa30d27bcd1c2251818f553093d8e44da31faa0d3956f9e2c8 | 2026-06-17T00:11:00Z | 2026-06-17T00:15:00Z | Tue 2026-06-16 18:11 CST | Tue 2026-06-16 18:15 CST |   | Pull 1.4 GB, arm64. Needed for the first of two conversions. |
| S28 | boot-slc-01 | stage |   | 5.2.1 | sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca | 2026-06-17T00:11:00Z | 2026-06-17T00:12:00Z | Tue 2026-06-16 18:11 MDT | Tue 2026-06-16 18:12 MDT |   | Pull 1.9 GB, amd64. |
| S29 | boot-den-01 | stage |   | 5.2.1 | sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca | 2026-06-17T00:11:00Z | 2026-06-17T00:12:00Z | Tue 2026-06-16 18:11 MDT | Tue 2026-06-16 18:12 MDT |   | Pull 1.9 GB, amd64. |
| S30 | boot-mci-01 | stage |   | 5.2.1 | sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca | 2026-06-17T00:11:00Z | 2026-06-17T00:13:00Z | Tue 2026-06-16 19:11 CDT | Tue 2026-06-16 19:13 CDT |   | Pull 1.9 GB, amd64. |
| S31 | rpc-slc-01 | stage |   | 5.2.1 | sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca | 2026-06-17T00:11:00Z | 2026-06-17T00:12:00Z | Tue 2026-06-16 18:11 MDT | Tue 2026-06-16 18:12 MDT |   | Pull 1.9 GB, amd64. |
| S32 | rpc-slc-02 | stage |   | 5.2.1 | sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca | 2026-06-17T00:11:00Z | 2026-06-17T00:12:00Z | Tue 2026-06-16 18:11 MDT | Tue 2026-06-16 18:12 MDT |   | Pull 1.9 GB, amd64. |
| S33 | rpc-boi-01 | stage |   | 5.2.1 | sha256:a5df20a52da734d12cd17e224a83a51867eb3433e34aeaa0d9cfeb42b94bcc55 | 2026-06-17T00:11:00Z | 2026-06-17T00:12:00Z | Tue 2026-06-16 18:11 MDT | Tue 2026-06-16 18:12 MDT |   | Pull 1.9 GB, arm64. |
| S34 | rpc-den-01 | stage |   | 5.2.1 | sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca | 2026-06-17T00:11:00Z | 2026-06-17T00:12:00Z | Tue 2026-06-16 18:11 MDT | Tue 2026-06-16 18:12 MDT |   | Pull 1.9 GB, amd64. |
| S35 | rpc-den-02 | stage |   | 5.2.1 | sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca | 2026-06-17T00:11:00Z | 2026-06-17T00:12:00Z | Tue 2026-06-16 18:11 MDT | Tue 2026-06-16 18:12 MDT |   | Pull 1.9 GB, amd64. |
| S36 | rpc-phx-01 | stage |   | 5.2.1 | sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca | 2026-06-17T00:11:00Z | 2026-06-17T00:12:00Z | Tue 2026-06-16 17:11 MST | Tue 2026-06-16 17:12 MST |   | Pull 1.9 GB, amd64. |
| S37 | rpc-mci-01 | stage |   | 5.2.1 | sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca | 2026-06-17T00:11:00Z | 2026-06-17T00:13:00Z | Tue 2026-06-16 19:11 CDT | Tue 2026-06-16 19:13 CDT |   | Pull 1.9 GB, amd64. |
| S38 | rpc-mem-01 | stage |   | 5.2.1 | sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca | 2026-06-17T00:11:00Z | 2026-06-17T00:12:00Z | Tue 2026-06-16 19:11 CDT | Tue 2026-06-16 19:12 CDT |   | Pull 1.9 GB, amd64. |
| S39 | rpc-mem-02 | stage |   | 5.2.1 | sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca | 2026-06-17T00:11:00Z | 2026-06-17T00:12:00Z | Tue 2026-06-16 19:11 CDT | Tue 2026-06-16 19:12 CDT |   | Pull 1.9 GB, amd64. |
| S40 | rpc-yxe-01 | stage |   | 4.9.6 | sha256:c24903e607226ceabd6b5bea2bc8a66dbbf4341b5d9d570e0a6835d3172a6e20 | 2026-06-17T00:11:00Z | 2026-06-17T00:15:00Z | Tue 2026-06-16 18:11 CST | Tue 2026-06-16 18:15 CST |   | Pull 1.4 GB, amd64. Needed for the first of two conversions. |
| S41 | arc-slc-01 | stage |   | 5.2.1 | sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca | 2026-06-17T00:11:00Z | 2026-06-17T00:12:00Z | Tue 2026-06-16 18:11 MDT | Tue 2026-06-16 18:12 MDT |   | Pull 1.9 GB, amd64. |
| S42 | arc-den-01 | stage |   | 5.2.1 | sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca | 2026-06-17T00:11:00Z | 2026-06-17T00:12:00Z | Tue 2026-06-16 18:11 MDT | Tue 2026-06-16 18:12 MDT |   | Pull 1.9 GB, amd64. |
| S43 | arc-mem-01 | stage |   | 5.2.1 | sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca | 2026-06-17T00:11:00Z | 2026-06-17T00:12:00Z | Tue 2026-06-16 19:11 CDT | Tue 2026-06-16 19:12 CDT |   | Pull 1.9 GB, amd64. |
| S44 | arc-den-01 | prepare |   | 5.2.1 | sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca | 2026-06-17T00:15:00Z | 2026-06-17T18:03:00Z | Tue 2026-06-16 18:15 MDT | Wed 2026-06-17 12:03 MDT | S42 | 2885 GB copied and converted on the 4,000 GB spare volume (3750 GB needed); node keeps running. |
| S45 | val-yxe-01 | stage |   | 5.2.1 | sha256:a5df20a52da734d12cd17e224a83a51867eb3433e34aeaa0d9cfeb42b94bcc55 | 2026-06-17T00:16:00Z | 2026-06-17T00:22:00Z | Tue 2026-06-16 18:16 CST | Tue 2026-06-16 18:22 CST | S27 | Pull 1.9 GB, arm64. |
| S46 | rpc-yxe-01 | stage |   | 5.2.1 | sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca | 2026-06-17T00:16:00Z | 2026-06-17T00:22:00Z | Tue 2026-06-16 18:16 CST | Tue 2026-06-16 18:22 CST | S40 | Pull 1.9 GB, amd64. |
| B01 | val-slc-02 | upgrade | 4.9.6 | 5.2.1 | sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca | 2026-06-17T05:30:00Z | 2026-06-17T07:45:00Z | Tue 2026-06-16 23:30 MDT | Wed 2026-06-17 01:45 MDT | S10 | First validator on 5.2.1. The 48 hours run from the end of its watch. 179 GB nvme: stop 5, copy 21.5, convert 44.8, start 10, watch 15, back-out 36.5 = 132.7. |
| B02 | rpc-slc-02 | upgrade | 4.9.6 | 5.2.1 | sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca | 2026-06-17T05:30:00Z | 2026-06-17T07:55:00Z | Tue 2026-06-16 23:30 MDT | Wed 2026-06-17 01:55 MDT |   | First rpc node on 5.2.1. 197 GB nvme: stop 5, copy 23.6, convert 49.2, start 10, watch 15, back-out 38.6 = 141.5. |
| S47 | val-mty-01 | stage |   | 5.2.1 | sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca | 2026-06-17T06:00:00Z | 2026-06-17T06:43:00Z | Wed 2026-06-17 00:00 CST | Wed 2026-06-17 00:43 CST |   | Pull 1.9 GB, amd64. At night: the site link is 6 Mbps and the clerks use it by day. |
| S48 | rpc-mty-01 | stage |   | 4.9.6 | sha256:c24903e607226ceabd6b5bea2bc8a66dbbf4341b5d9d570e0a6835d3172a6e20 | 2026-06-17T06:45:00Z | 2026-06-17T07:17:00Z | Wed 2026-06-17 00:45 CST | Wed 2026-06-17 01:17 CST |   | Pull 1.4 GB, amd64. Needed for the first of two conversions. |
| S49 | rpc-mty-01 | stage |   | 5.2.1 | sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca | 2026-06-17T07:20:00Z | 2026-06-17T08:03:00Z | Wed 2026-06-17 01:20 CST | Wed 2026-06-17 02:03 CST | S48 | Pull 1.9 GB, amd64. At night: the site link is 6 Mbps and the clerks use it by day. |
| B03 | val-yxe-01 | upgrade | 4.7.2 | 4.9.6 | sha256:3d81124bc0c6a9aa30d27bcd1c2251818f553093d8e44da31faa0d3956f9e2c8 | 2026-06-17T07:20:00Z | 2026-06-17T10:00:00Z | Wed 2026-06-17 01:20 CST | Wed 2026-06-17 04:00 CST | S10 | First of two bookings: both conversions together need 250.2 min and the window is 240. 190 GB ssd: stop 5, copy 45.6, convert 19.0, start 10, watch 15, back-out 60.6 = 155.2. |
| R01 | val-slc-02 | upgrade-reserve | 4.9.6 | 5.2.1 | sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca | 2026-06-17T07:45:00Z | 2026-06-17T10:00:00Z | Wed 2026-06-17 01:45 MDT | Wed 2026-06-17 04:00 MDT | !B01 | RESERVE: runs only if the first booking did not succeed. 179 GB nvme: stop 5, copy 21.5, convert 44.8, start 10, watch 15, back-out 36.5 = 132.7. |
| B04 | boot-slc-01 | upgrade | 4.9.6 | 5.2.1 | sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca | 2026-06-18T05:30:00Z | 2026-06-18T07:40:00Z | Wed 2026-06-17 23:30 MDT | Thu 2026-06-18 01:40 MDT |   | First bootnode on 5.2.1. 171 GB nvme: stop 5, copy 20.5, convert 42.8, start 10, watch 15, back-out 35.5 = 128.8. |
| B05 | arc-den-01 | changeover | 4.9.4 | 5.2.1 | sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca | 2026-06-18T05:30:00Z | 2026-06-18T06:25:00Z | Wed 2026-06-17 23:30 MDT | Thu 2026-06-18 00:25 MDT | S44 | First archive on 5.2.1. stop 5, changeover 5, start 10, watch 15, back-out 20 = 55. |
| R02 | rpc-slc-02 | upgrade-reserve | 4.9.6 | 5.2.1 | sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca | 2026-06-18T05:30:00Z | 2026-06-18T07:55:00Z | Wed 2026-06-17 23:30 MDT | Thu 2026-06-18 01:55 MDT | !B02 | RESERVE: runs only if the first booking did not succeed. 197 GB nvme: stop 5, copy 23.6, convert 49.2, start 10, watch 15, back-out 38.6 = 141.5. |
| R03 | val-yxe-01 | upgrade-reserve | 4.7.2 | 4.9.6 | sha256:3d81124bc0c6a9aa30d27bcd1c2251818f553093d8e44da31faa0d3956f9e2c8 | 2026-06-18T06:00:00Z | 2026-06-18T08:40:00Z | Thu 2026-06-18 00:00 CST | Thu 2026-06-18 02:40 CST | S10 !B03 | RESERVE: runs only if the first booking did not succeed. 190 GB ssd: stop 5, copy 45.6, convert 19.0, start 10, watch 15, back-out 60.6 = 155.2. |
| R04 | boot-slc-01 | upgrade-reserve | 4.9.6 | 5.2.1 | sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca | 2026-06-19T05:30:00Z | 2026-06-19T07:40:00Z | Thu 2026-06-18 23:30 MDT | Fri 2026-06-19 01:40 MDT | !B04 | RESERVE: runs only if the first booking did not succeed. 171 GB nvme: stop 5, copy 20.5, convert 42.8, start 10, watch 15, back-out 35.5 = 128.8. |
| R05 | arc-den-01 | changeover-reserve | 4.9.4 | 5.2.1 | sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca | 2026-06-19T05:30:00Z | 2026-06-19T06:25:00Z | Thu 2026-06-18 23:30 MDT | Fri 2026-06-19 00:25 MDT | !B05 | RESERVE: runs only if the first booking did not succeed. stop 5, changeover 5, start 10, watch 15, back-out 20 = 55. |

… (67 more rows in the original file)

## rehearsal\_clean.log

[Open the file](output/rehearsal_clean.log) · log, 106 KB

```
{"time": "2026-06-17T00:00:00Z", "booking": "-", "node": "-", "action": "controller", "result": "started", "plan_sha256": "765cac9fc976da0eb2b277619d98855f59e3f681be5c770d509d677aaf875c14", "head": 8531208, "earliest_juniper": "2026-06-26T15:06:00Z", "no_bookings_from": "2026-06-25T15:06:00Z", "seq": 1}
{"time": "2026-06-17T00:00:00Z", "booking": "S01", "node": "fleet", "action": "check-fleet", "result": "as_recorded", "nodes": 32, "seq": 2}
{"time": "2026-06-17T00:01:00Z", "booking": "S02", "node": "val-slc-01", "action": "vote", "result": "done", "votes": 1, "set_size": 14, "seq": 3}
{"time": "2026-06-17T00:01:00Z", "booking": "S03", "node": "val-slc-02", "action": "vote", "result": "done", "votes": 2, "set_size": 14, "seq": 4}
{"time": "2026-06-17T00:01:00Z", "booking": "S04", "node": "val-den-01", "action": "vote", "result": "done", "votes": 3, "set_size": 14, "seq": 5}
{"time": "2026-06-17T00:01:00Z", "booking": "S05", "node": "val-den-02", "action": "vote", "result": "done", "votes": 4, "set_size": 14, "seq": 6}
{"time": "2026-06-17T00:01:00Z", "booking": "S06", "node": "val-rno-01a", "action": "vote", "result": "done", "votes": 5, "set_size": 14, "seq": 7}
{"time": "2026-06-17T00:01:00Z", "booking": "S07", "node": "val-uin-01", "action": "vote", "result": "done", "votes": 6, "set_size": 14, "seq": 8}
{"time": "2026-06-17T00:01:00Z", "booking": "S08", "node": "val-boi-01", "action": "vote", "result": "done", "votes": 7, "set_size": 14, "seq": 9}
{"time": "2026-06-17T00:01:00Z", "booking": "S09", "node": "val-phx-01", "action": "vote", "result": "done", "votes": 8, "set_size": 14, "seq": 10}
{"time": "2026-06-17T00:03:00Z", "booking": "S10", "node": "fleet", "action": "check-set", "result": "ok", "validators": 13, "quorum": 9, "seq": 11}
{"time": "2026-06-17T00:10:00Z", "booking": "S11", "node": "val-mem-01", "action": "push_config", "result": "done", "genesis_sha256_next_start": "b5f5c073079b118e0ebbfc0d739c170efcd1c235007606f258a751b79bbf4e75", "seq": 12}
{"time": "2026-06-17T00:10:00Z", "booking": "S12", "node": "rpc-den-02", "action": "push_config", "result": "done", "genesis_sha256_next_start": "b5f5c073079b118e0ebbfc0d739c170efcd1c235007606f258a751b79bbf4e75", "seq": 13}
{"time": "2026-06-17T00:10:00Z", "booking": "S13", "node": "arc-mem-01", "action": "push_config", "result": "done", "genesis_sha256_next_start": "b5f5c073079b118e0ebbfc0d739c170efcd1c235007606f258a751b79bbf4e75", "seq": 14}
{"time": "2026-06-17T00:11:00Z", "booking": "S14", "node": "val-slc-01", "action": "stage", "result": "started", "job": "J0001", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 15}
{"time": "2026-06-17T00:11:00Z", "booking": "S15", "node": "val-slc-02", "action": "stage", "result": "started", "job": "J0002", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 16}
{"time": "2026-06-17T00:11:00Z", "booking": "S16", "node": "val-uin-01", "action": "stage", "result": "started", "job": "J0003", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 17}
{"time": "2026-06-17T00:11:00Z", "booking": "S17", "node": "val-den-01", "action": "stage", "result": "started", "job": "J0004", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 18}
{"time": "2026-06-17T00:11:00Z", "booking": "S18", "node": "val-den-02", "action": "stage", "result": "started", "job": "J0005", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 19}
{"time": "2026-06-17T00:11:00Z", "booking": "S19", "node": "val-rno-01a", "action": "stage", "result": "started", "job": "J0006", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 20}
{"time": "2026-06-17T00:11:00Z", "booking": "S20", "node": "val-rno-01b", "action": "stage", "result": "started", "job": "J0007", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 21}
{"time": "2026-06-17T00:11:00Z", "booking": "S21", "node": "val-boi-01", "action": "stage", "result": "started", "job": "J0008", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 22}
{"time": "2026-06-17T00:11:00Z", "booking": "S22", "node": "val-boi-02", "action": "stage", "result": "started", "job": "J0009", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 23}
{"time": "2026-06-17T00:11:00Z", "booking": "S23", "node": "val-phx-01", "action": "stage", "result": "started", "job": "J0010", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 24}
{"time": "2026-06-17T00:11:00Z", "booking": "S24", "node": "val-phx-02", "action": "stage", "result": "started", "job": "J0011", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 25}
{"time": "2026-06-17T00:11:00Z", "booking": "S25", "node": "val-mci-01", "action": "stage", "result": "started", "job": "J0012", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 26}
{"time": "2026-06-17T00:11:00Z", "booking": "S26", "node": "val-mem-01", "action": "stage", "result": "started", "job": "J0013", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 27}
{"time": "2026-06-17T00:11:00Z", "booking": "S27", "node": "val-yxe-01", "action": "stage", "result": "started", "job": "J0014", "digest": "sha256:3d81124bc0c6a9aa30d27bcd1c2251818f553093d8e44da31faa0d3956f9e2c8", "seq": 28}
{"time": "2026-06-17T00:11:00Z", "booking": "S28", "node": "boot-slc-01", "action": "stage", "result": "started", "job": "J0015", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 29}
{"time": "2026-06-17T00:11:00Z", "booking": "S29", "node": "boot-den-01", "action": "stage", "result": "started", "job": "J0016", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 30}
{"time": "2026-06-17T00:11:00Z", "booking": "S30", "node": "boot-mci-01", "action": "stage", "result": "started", "job": "J0017", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 31}
{"time": "2026-06-17T00:11:00Z", "booking": "S31", "node": "rpc-slc-01", "action": "stage", "result": "started", "job": "J0018", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 32}
{"time": "2026-06-17T00:11:00Z", "booking": "S32", "node": "rpc-slc-02", "action": "stage", "result": "started", "job": "J0019", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 33}
{"time": "2026-06-17T00:11:00Z", "booking": "S33", "node": "rpc-boi-01", "action": "stage", "result": "started", "job": "J0020", "digest": "sha256:a5df20a52da734d12cd17e224a83a51867eb3433e34aeaa0d9cfeb42b94bcc55", "seq": 34}
{"time": "2026-06-17T00:11:00Z", "booking": "S34", "node": "rpc-den-01", "action": "stage", "result": "started", "job": "J0021", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 35}
{"time": "2026-06-17T00:11:00Z", "booking": "S35", "node": "rpc-den-02", "action": "stage", "result": "started", "job": "J0022", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 36}
{"time": "2026-06-17T00:11:00Z", "booking": "S36", "node": "rpc-phx-01", "action": "stage", "result": "started", "job": "J0023", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 37}
{"time": "2026-06-17T00:11:00Z", "booking": "S37", "node": "rpc-mci-01", "action": "stage", "result": "started", "job": "J0024", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 38}
{"time": "2026-06-17T00:11:00Z", "booking": "S38", "node": "rpc-mem-01", "action": "stage", "result": "started", "job": "J0025", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 39}
{"time": "2026-06-17T00:11:00Z", "booking": "S39", "node": "rpc-mem-02", "action": "stage", "result": "started", "job": "J0026", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 40}
{"time": "2026-06-17T00:11:00Z", "booking": "S40", "node": "rpc-yxe-01", "action": "stage", "result": "started", "job": "J0027", "digest": "sha256:c24903e607226ceabd6b5bea2bc8a66dbbf4341b5d9d570e0a6835d3172a6e20", "seq": 41}
{"time": "2026-06-17T00:11:00Z", "booking": "S41", "node": "arc-slc-01", "action": "stage", "result": "started", "job": "J0028", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 42}
{"time": "2026-06-17T00:11:00Z", "booking": "S42", "node": "arc-den-01", "action": "stage", "result": "started", "job": "J0029", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 43}
{"time": "2026-06-17T00:11:00Z", "booking": "S43", "node": "arc-mem-01", "action": "stage", "result": "started", "job": "J0030", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 44}
{"time": "2026-06-17T00:12:00Z", "booking": "S14", "node": "val-slc-01", "action": "stage", "result": "done", "job": "J0001", "finished": "2026-06-17T00:12:00Z", "seq": 45}
{"time": "2026-06-17T00:12:00Z", "booking": "S15", "node": "val-slc-02", "action": "stage", "result": "done", "job": "J0002", "finished": "2026-06-17T00:12:00Z", "seq": 46}
{"time": "2026-06-17T00:12:00Z", "booking": "S16", "node": "val-uin-01", "action": "stage", "result": "done", "job": "J0003", "finished": "2026-06-17T00:12:00Z", "seq": 47}
{"time": "2026-06-17T00:12:00Z", "booking": "S17", "node": "val-den-01", "action": "stage", "result": "done", "job": "J0004", "finished": "2026-06-17T00:12:00Z", "seq": 48}
{"time": "2026-06-17T00:12:00Z", "booking": "S18", "node": "val-den-02", "action": "stage", "result": "done", "job": "J0005", "finished": "2026-06-17T00:12:00Z", "seq": 49}
{"time": "2026-06-17T00:12:00Z", "booking": "S19", "node": "val-rno-01a", "action": "stage", "result": "done", "job": "J0006", "finished": "2026-06-17T00:12:00Z", "seq": 50}
{"time": "2026-06-17T00:12:00Z", "booking": "S20", "node": "val-rno-01b", "action": "stage", "result": "done", "job": "J0007", "finished": "2026-06-17T00:12:00Z", "seq": 51}
{"time": "2026-06-17T00:12:00Z", "booking": "S21", "node": "val-boi-01", "action": "stage", "result": "done", "job": "J0008", "finished": "2026-06-17T00:12:00Z", "seq": 52}
{"time": "2026-06-17T00:12:00Z", "booking": "S22", "node": "val-boi-02", "action": "stage", "result": "done", "job": "J0009", "finished": "2026-06-17T00:12:00Z", "seq": 53}
{"time": "2026-06-17T00:12:00Z", "booking": "S23", "node": "val-phx-01", "action": "stage", "result": "done", "job": "J0010", "finished": "2026-06-17T00:12:00Z", "seq": 54}
{"time": "2026-06-17T00:12:00Z", "booking": "S24", "node": "val-phx-02", "action": "stage", "result": "done", "job": "J0011", "finished": "2026-06-17T00:12:00Z", "seq": 55}
{"time": "2026-06-17T00:12:00Z", "booking": "S26", "node": "val-mem-01", "action": "stage", "result": "done", "job": "J0013", "finished": "2026-06-17T00:12:00Z", "seq": 56}
{"time": "2026-06-17T00:12:00Z", "booking": "S28", "node": "boot-slc-01", "action": "stage", "result": "done", "job": "J0015", "finished": "2026-06-17T00:12:00Z", "seq": 57}
{"time": "2026-06-17T00:12:00Z", "booking": "S29", "node": "boot-den-01", "action": "stage", "result": "done", "job": "J0016", "finished": "2026-06-17T00:12:00Z", "seq": 58}
{"time": "2026-06-17T00:12:00Z", "booking": "S31", "node": "rpc-slc-01", "action": "stage", "result": "done", "job": "J0018", "finished": "2026-06-17T00:12:00Z", "seq": 59}
{"time": "2026-06-17T00:12:00Z", "booking": "S32", "node": "rpc-slc-02", "action": "stage", "result": "done", "job": "J0019", "finished": "2026-06-17T00:12:00Z", "seq": 60}

… (the rest is in the original file)
```

## rehearsal\_drill.log

[Open the file](output/rehearsal_drill.log) · log, 113 KB

```
{"time": "2026-06-17T00:00:00Z", "booking": "-", "node": "-", "action": "controller", "result": "started", "plan_sha256": "765cac9fc976da0eb2b277619d98855f59e3f681be5c770d509d677aaf875c14", "faults": "inputs/faults_drill.json", "head": 8531208, "earliest_juniper": "2026-06-26T15:06:00Z", "no_bookings_from": "2026-06-25T15:06:00Z", "seq": 1}
{"time": "2026-06-17T00:00:00Z", "booking": "S01", "node": "fleet", "action": "check-fleet", "result": "as_recorded", "nodes": 32, "seq": 2}
{"time": "2026-06-17T00:01:00Z", "booking": "S02", "node": "val-slc-01", "action": "vote", "result": "done", "votes": 1, "set_size": 14, "seq": 3}
{"time": "2026-06-17T00:01:00Z", "booking": "S03", "node": "val-slc-02", "action": "vote", "result": "done", "votes": 2, "set_size": 14, "seq": 4}
{"time": "2026-06-17T00:01:00Z", "booking": "S04", "node": "val-den-01", "action": "vote", "result": "done", "votes": 3, "set_size": 14, "seq": 5}
{"time": "2026-06-17T00:01:00Z", "booking": "S05", "node": "val-den-02", "action": "vote", "result": "done", "votes": 4, "set_size": 14, "seq": 6}
{"time": "2026-06-17T00:01:00Z", "booking": "S06", "node": "val-rno-01a", "action": "vote", "result": "done", "votes": 5, "set_size": 14, "seq": 7}
{"time": "2026-06-17T00:01:00Z", "booking": "S07", "node": "val-uin-01", "action": "vote", "result": "done", "votes": 6, "set_size": 14, "seq": 8}
{"time": "2026-06-17T00:01:00Z", "booking": "S08", "node": "val-boi-01", "action": "vote", "result": "done", "votes": 7, "set_size": 14, "seq": 9}
{"time": "2026-06-17T00:01:00Z", "booking": "S09", "node": "val-phx-01", "action": "vote", "result": "done", "votes": 8, "set_size": 14, "seq": 10}
{"time": "2026-06-17T00:03:00Z", "booking": "S10", "node": "fleet", "action": "check-set", "result": "ok", "validators": 13, "quorum": 9, "seq": 11}
{"time": "2026-06-17T00:10:00Z", "booking": "S11", "node": "val-mem-01", "action": "push_config", "result": "done", "genesis_sha256_next_start": "b5f5c073079b118e0ebbfc0d739c170efcd1c235007606f258a751b79bbf4e75", "seq": 12}
{"time": "2026-06-17T00:10:00Z", "booking": "S12", "node": "rpc-den-02", "action": "push_config", "result": "done", "genesis_sha256_next_start": "b5f5c073079b118e0ebbfc0d739c170efcd1c235007606f258a751b79bbf4e75", "seq": 13}
{"time": "2026-06-17T00:10:00Z", "booking": "S13", "node": "arc-mem-01", "action": "push_config", "result": "done", "genesis_sha256_next_start": "b5f5c073079b118e0ebbfc0d739c170efcd1c235007606f258a751b79bbf4e75", "seq": 14}
{"time": "2026-06-17T00:11:00Z", "booking": "S14", "node": "val-slc-01", "action": "stage", "result": "started", "job": "J0001", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 15}
{"time": "2026-06-17T00:11:00Z", "booking": "S15", "node": "val-slc-02", "action": "stage", "result": "started", "job": "J0002", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 16}
{"time": "2026-06-17T00:11:00Z", "booking": "S16", "node": "val-uin-01", "action": "stage", "result": "started", "job": "J0003", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 17}
{"time": "2026-06-17T00:11:00Z", "booking": "S17", "node": "val-den-01", "action": "stage", "result": "started", "job": "J0004", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 18}
{"time": "2026-06-17T00:11:00Z", "booking": "S18", "node": "val-den-02", "action": "stage", "result": "started", "job": "J0005", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 19}
{"time": "2026-06-17T00:11:00Z", "booking": "S19", "node": "val-rno-01a", "action": "stage", "result": "started", "job": "J0006", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 20}
{"time": "2026-06-17T00:11:00Z", "booking": "S20", "node": "val-rno-01b", "action": "stage", "result": "started", "job": "J0007", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 21}
{"time": "2026-06-17T00:11:00Z", "booking": "S21", "node": "val-boi-01", "action": "stage", "result": "started", "job": "J0008", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 22}
{"time": "2026-06-17T00:11:00Z", "booking": "S22", "node": "val-boi-02", "action": "stage", "result": "started", "job": "J0009", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 23}
{"time": "2026-06-17T00:11:00Z", "booking": "S23", "node": "val-phx-01", "action": "stage", "result": "started", "job": "J0010", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 24}
{"time": "2026-06-17T00:11:00Z", "booking": "S24", "node": "val-phx-02", "action": "stage", "result": "started", "job": "J0011", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 25}
{"time": "2026-06-17T00:11:00Z", "booking": "S25", "node": "val-mci-01", "action": "stage", "result": "started", "job": "J0012", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 26}
{"time": "2026-06-17T00:11:00Z", "booking": "S26", "node": "val-mem-01", "action": "stage", "result": "started", "job": "J0013", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 27}
{"time": "2026-06-17T00:11:00Z", "booking": "S27", "node": "val-yxe-01", "action": "stage", "result": "started", "job": "J0014", "digest": "sha256:3d81124bc0c6a9aa30d27bcd1c2251818f553093d8e44da31faa0d3956f9e2c8", "seq": 28}
{"time": "2026-06-17T00:11:00Z", "booking": "S28", "node": "boot-slc-01", "action": "stage", "result": "started", "job": "J0015", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 29}
{"time": "2026-06-17T00:11:00Z", "booking": "S29", "node": "boot-den-01", "action": "stage", "result": "started", "job": "J0016", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 30}
{"time": "2026-06-17T00:11:00Z", "booking": "S30", "node": "boot-mci-01", "action": "stage", "result": "started", "job": "J0017", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 31}
{"time": "2026-06-17T00:11:00Z", "booking": "S31", "node": "rpc-slc-01", "action": "stage", "result": "started", "job": "J0018", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 32}
{"time": "2026-06-17T00:11:00Z", "booking": "S32", "node": "rpc-slc-02", "action": "stage", "result": "started", "job": "J0019", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 33}
{"time": "2026-06-17T00:11:00Z", "booking": "S33", "node": "rpc-boi-01", "action": "stage", "result": "started", "job": "J0020", "digest": "sha256:a5df20a52da734d12cd17e224a83a51867eb3433e34aeaa0d9cfeb42b94bcc55", "seq": 34}
{"time": "2026-06-17T00:11:00Z", "booking": "S34", "node": "rpc-den-01", "action": "stage", "result": "started", "job": "J0021", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 35}
{"time": "2026-06-17T00:11:00Z", "booking": "S35", "node": "rpc-den-02", "action": "stage", "result": "started", "job": "J0022", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 36}
{"time": "2026-06-17T00:11:00Z", "booking": "S36", "node": "rpc-phx-01", "action": "stage", "result": "started", "job": "J0023", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 37}
{"time": "2026-06-17T00:11:00Z", "booking": "S37", "node": "rpc-mci-01", "action": "stage", "result": "started", "job": "J0024", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 38}
{"time": "2026-06-17T00:11:00Z", "booking": "S38", "node": "rpc-mem-01", "action": "stage", "result": "started", "job": "J0025", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 39}
{"time": "2026-06-17T00:11:00Z", "booking": "S39", "node": "rpc-mem-02", "action": "stage", "result": "started", "job": "J0026", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 40}
{"time": "2026-06-17T00:11:00Z", "booking": "S40", "node": "rpc-yxe-01", "action": "stage", "result": "started", "job": "J0027", "digest": "sha256:c24903e607226ceabd6b5bea2bc8a66dbbf4341b5d9d570e0a6835d3172a6e20", "seq": 41}
{"time": "2026-06-17T00:11:00Z", "booking": "S41", "node": "arc-slc-01", "action": "stage", "result": "started", "job": "J0028", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 42}
{"time": "2026-06-17T00:11:00Z", "booking": "S42", "node": "arc-den-01", "action": "stage", "result": "started", "job": "J0029", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 43}
{"time": "2026-06-17T00:11:00Z", "booking": "S43", "node": "arc-mem-01", "action": "stage", "result": "started", "job": "J0030", "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca", "seq": 44}
{"time": "2026-06-17T00:12:00Z", "booking": "S14", "node": "val-slc-01", "action": "stage", "result": "done", "job": "J0001", "finished": "2026-06-17T00:12:00Z", "seq": 45}
{"time": "2026-06-17T00:12:00Z", "booking": "S15", "node": "val-slc-02", "action": "stage", "result": "done", "job": "J0002", "finished": "2026-06-17T00:12:00Z", "seq": 46}
{"time": "2026-06-17T00:12:00Z", "booking": "S16", "node": "val-uin-01", "action": "stage", "result": "done", "job": "J0003", "finished": "2026-06-17T00:12:00Z", "seq": 47}
{"time": "2026-06-17T00:12:00Z", "booking": "S17", "node": "val-den-01", "action": "stage", "result": "done", "job": "J0004", "finished": "2026-06-17T00:12:00Z", "seq": 48}
{"time": "2026-06-17T00:12:00Z", "booking": "S18", "node": "val-den-02", "action": "stage", "result": "done", "job": "J0005", "finished": "2026-06-17T00:12:00Z", "seq": 49}
{"time": "2026-06-17T00:12:00Z", "booking": "S19", "node": "val-rno-01a", "action": "stage", "result": "done", "job": "J0006", "finished": "2026-06-17T00:12:00Z", "seq": 50}
{"time": "2026-06-17T00:12:00Z", "booking": "S20", "node": "val-rno-01b", "action": "stage", "result": "done", "job": "J0007", "finished": "2026-06-17T00:12:00Z", "seq": 51}
{"time": "2026-06-17T00:12:00Z", "booking": "S21", "node": "val-boi-01", "action": "stage", "result": "done", "job": "J0008", "finished": "2026-06-17T00:12:00Z", "seq": 52}
{"time": "2026-06-17T00:12:00Z", "booking": "S22", "node": "val-boi-02", "action": "stage", "result": "done", "job": "J0009", "finished": "2026-06-17T00:12:00Z", "seq": 53}
{"time": "2026-06-17T00:12:00Z", "booking": "S23", "node": "val-phx-01", "action": "stage", "result": "done", "job": "J0010", "finished": "2026-06-17T00:12:00Z", "seq": 54}
{"time": "2026-06-17T00:12:00Z", "booking": "S24", "node": "val-phx-02", "action": "stage", "result": "done", "job": "J0011", "finished": "2026-06-17T00:12:00Z", "seq": 55}
{"time": "2026-06-17T00:12:00Z", "booking": "S26", "node": "val-mem-01", "action": "stage", "result": "done", "job": "J0013", "finished": "2026-06-17T00:12:00Z", "seq": 56}
{"time": "2026-06-17T00:12:00Z", "booking": "S28", "node": "boot-slc-01", "action": "stage", "result": "done", "job": "J0015", "finished": "2026-06-17T00:12:00Z", "seq": 57}
{"time": "2026-06-17T00:12:00Z", "booking": "S29", "node": "boot-den-01", "action": "stage", "result": "done", "job": "J0016", "finished": "2026-06-17T00:12:00Z", "seq": 58}
{"time": "2026-06-17T00:12:00Z", "booking": "S31", "node": "rpc-slc-01", "action": "stage", "result": "done", "job": "J0018", "finished": "2026-06-17T00:12:00Z", "seq": 59}

… (the rest is in the original file)
```

## rollout.py

[Open the file](output/rollout.py) · Python code, 67 KB

```
#!/usr/bin/env python3
"""rollout.py - drives CHG-2026-0611, Waybill network to Cordage 5.2.1

  python3 rollout.py --plan plan.csv --state run.json --log out.log [--faults inputs/faults_drill.json]
  python3 rollout.py --plan plan.csv --state run.json --log out.log --release B06

Keep this file next to the inputs folder. Python 3.9 or later, standard library only.
Nodes are read and changed through nodectl and nothing else. The register, node facts,
manifest and genesis file in inputs are read for sites, sizes, digests and block times.

STOPPING AND CARRYING ON
  Kill it at any point and run the same command again. Progress is in --state; nodectl's
  own rehearsal state sits beside it (run.json -> run.fleet.json). To start over, delete both
  files and the log.

HOLDS (NCS-014 9.5)
  When a validator fails it is backed out and a hold is set on its booking. Other work goes on.
  --release BOOKING lifts the hold and returns; it touches no node.
  Rehearsal: the simulated clock does not wait for people, so when the next validator booking
  falls due under a hold the controller stops with exit code 3. Release, then run the first
  command again; no simulated time has passed.
  Live: the controller keeps running. Give --release from a second terminal. A validator booking
  that is due under a hold is refused once it can no longer fit, and its reserve is tried.

EXIT CODES   0 all nodes on target   1 finished, some nodes not on target
             2 bad arguments, plan or state   3 stopped at a hold (rehearsal only)

PLAN   action is verb or verb:argument. A booking ID starting with S is a step without a booking.
  depends_on   B06        B06 must have succeeded
               B01|R01    either must have succeeded
               !B06       run only if B06 has finished without succeeding (reserve bookings)
  Two digests in image_digest, separated by ';', are two conversions, in that order.

HOW SOME RULES ARE APPLIED
  9.4  A validator on 5.2.1 is started with its signer off; the signer goes on after the node has
       been shown to follow the chain. 4.x has no live signer switch (release notes, section 1),
       so a 4.x validator is started signing and counts as out of service until shown to follow.
  6.2  A booked validator counts as out until the end of its booking, even if it finishes early.
  9.5  Before the conversion, a booking that can no longer be finished and backed out in time is backed
       out. After it, a healthy node that is up to 3 minutes late is kept and watched to the end: taking
       it back would be the greater risk. If it then fails in its last minutes the back-out can end up
       to 3 minutes after the booking; the log says so (inside_booking false).
  10.2 The earliest Juniper time is worked out from the head at the first run and the block times in
       genesis.json, with no slow blocks.
  After the earliest Juniper time a failed node is not started on 4.x: its copy is put back and
  it is left stopped, because a 4.x node that meets a Juniper block has to be resynced.
"""
import argparse, csv, datetime as dt, hashlib, importlib.util, json, math, os, re, sys, zipfile
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
FMT = "%Y-%m-%dT%H:%M:%SZ"
COLUMNS = ("booking node action from_release to_release image_digest start_utc end_utc "
           "start_local end_local depends_on notes").split()
BOOKED = {"upgrade", "changeover", "move-signer"}
STEPS = {"check-fleet", "vote-remove", "check-set", "push-config", "stage", "prepare", "redirect", "check-ready",
         "stop-below-milestone", "stop-stragglers", "check-chain", "check-final"}
COPY = {"nvme": 500.0, "ssd": 250.0}                                    # GB/h, NCS-014 Appendix A
CONVERT = {7: {"nvme": 900.0, "ssd": 600.0}, 8: {"nvme": 240.0, "ssd": 120.0}}   # GB/h, release notes 3
STOP, START, WATCH, SWAP = 5, 10, 15, 5                                  # minutes, Appendix A
SOAK_H, FREEZE_H = 48, 24                                                # 4.4, 10.2
LATE = 3              # minutes; see 9.5 above
NEAR = 5              # blocks behind the head that still count as following
OVER = ("ok", "failed", "down", "refused", "not_needed", "skipped")     # final row states
# Site time zones. The second figure is the UTC offset in June 2026, used if the machine has no zone data.
ZONES = {"SLC1": ("America/Denver", -6), "DEN1": ("America/Denver", -6), "RNO1": ("America/Los_Angeles", -7),
         "UMF1": ("America/Denver", -6), "BOI1": ("America/Boise", -6), "PHX1": ("America/Phoenix", -7),
         "MCI1": ("America/Chicago", -5), "MEM1": ("America/Chicago", -5), "YXE1": ("America/Regina", -6),
         "MTY1": ("America/Monterrey", -6)}
# What the sites changed after the register was written (site_replies_2026-06-08.eml). Dates are the day it opens.
CLOSED = {("UMF1", "2026-06-20"), ("MCI1", "2026-06-18"), ("MCI1", "2026-06-22")}
OPENED = {"MCI1": [("2026-06-23", "00:00", "04:00")]}


def die(msg):
    print(f"rollout: {msg}", file=sys.stderr)
    sys.exit(2)


def utc(s):
    return dt.datetime.strptime(s, FMT)


def iso(t):
    if t.microsecond:
        t = t.replace(microsecond=0) + dt.timedelta(seconds=1)
    return t.strftime(FMT)


def mins(m):
    return dt.timedelta(minutes=m)


def to_utc(site, day, hhmm, next_day=False):
    """local date and time at a site -> naive UTC"""
    name, offset = ZONES[site]
    t = dt.datetime.strptime(f"{day} {hhmm}", "%Y-%m-%d %H:%M") + dt.timedelta(days=int(next_day))
    try:
        from zoneinfo import ZoneInfo
        return t.replace(tzinfo=ZoneInfo(name)).astimezone(dt.timezone.utc).replace(tzinfo=None)
    except Exception:
        return t - dt.timedelta(hours=offset)


def read_xlsx(path):
    """{sheet: [row dicts]} using the standard library"""
    ns = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
    rid = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"
    out = {}
    with zipfile.ZipFile(path) as z:
        shared = []
        if "xl/sharedStrings.xml" in z.namelist():
            shared = ["".join(t.text or "" for t in si.iter(f"{{{ns['m']}}}t"))
                      for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall("m:si", ns)]
        rels = {r.get("Id"): r.get("Target") for r in ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))}
        for sh in ET.fromstring(z.read("xl/workbook.xml")).find("m:sheets", ns):
            target = rels[sh.get(rid)].lstrip("/")
            root = ET.fromstring(z.read(target if target.startswith("xl/") else "xl/" + target))
            rows = []
            for r in root.iter(f"{{{ns['m']}}}row"):
                cells = {}
                for c in r.findall("m:c", ns):
                    v, kind = c.find("m:v", ns), c.get("t")
                    if kind == "s":
                        val = shared[int(v.text)]
                    elif kind == "inlineStr":
                        val = "".join(t.text or "" for t in c.iter(f"{{{ns['m']}}}t"))
                    else:
                        val = v.text if v is not None else ""
                    cells[re.match(r"[A-Z]+", c.get("r")).group()] = (val or "").strip()
                rows.append(cells)
            head = rows[0]
            out[sh.get("name")] = [{head[k]: r.get(k, "") for k in head} for r in rows[1:] if any(r.values())]
    return out


def building(address, city):
    """1350 S Pioneer Rd, Cage 14  and  1350 South Pioneer Road, Suite 220  are one building"""
    short = {"south": "s", "north": "n", "east": "e", "west": "w", "road": "rd", "street": "st", "avenue": "ave",
             "boulevard": "blvd"}
    words = re.sub(r"[^\w\s]", " ", address.split(",")[0].lower()).split()
    return " ".join(short.get(w, w) for w in words).upper() + ", " + city


class Data:
    """what the inputs folder says"""

    def __init__(self, folder):
        rd = lambda n: json.load(open(os.path.join(folder, n), encoding="utf-8"))
        self.folder = folder
        self.facts = {n["node"]: n for n in rd("node_facts_20260605.json")["nodes"]}
        reg = read_xlsx(os.path.join(folder, "fleet_register.xlsx"))
        sites = {s["Site"]: s for s in reg["Sites"]}
        self.nodes = {}
        for r in reg["Nodes"]:
            s = sites[r["Site"]]
            self.nodes[r["Node"]] = dict(role=r["Role"], site=r["Site"], pool=r["Read pool"],
                                         building=building(s["Building"], s["City"]))
        if set(self.nodes) != set(self.facts):
            die("fleet register and node facts do not list the same nodes")
        self.pools = {}
        for n, d in self.nodes.items():
            if d["pool"]:
                self.pools.setdefault(d["pool"], []).append(n)
        self.redirect_to = {p["Pool"]: p["Can be redirected to"] for p in reg["Read pools"]}
        self.images = {(r["release"], i["arch"]): i["digest"] for r in rd("release_manifest.json")["releases"]
                       for i in r["images"]}
        with open(os.path.join(folder, "genesis.json"), "rb") as fh:
            raw = fh.read()
        self.genesis_sha = hashlib.sha256(raw).hexdigest()
        cfg = json.loads(raw)["config"]
        self.juniper = cfg["juniperBlock"]
        self.periods = [(0, cfg["qbft"]["blockperiodseconds"])] + [
            (t["block"], t["blockperiodseconds"]) for t in cfg["transitions"]["qbft"]]
        self.windows = {s: self._windows(s, [w for w in reg["Booking windows"] if w["Site"] == s]) for s in sites}

    def _windows(self, site, rules):
        names, out, day = "Mon Tue Wed Thu Fri Sat Sun".split(), [], dt.date(2026, 6, 15)
        while day < dt.date(2026, 8, 1):
            d = day.isoformat()
            for w in rules:
                opens, closes = w["Opens (day and local time)"], w["Closes (local time)"]
                hit = names[day.weekday()] in re.findall(r"\b[A-Z][a-z]{2}\b", opens)
                if opens.startswith("Last Sunday of the month"):
                    hit = day.weekday() == 6 and (day + dt.timedelta(days=7)).month != day.month
                if hit and (site, d) not in CLOSED:
                    out.append((to_utc(site, d, opens[-5:]), to_utc(site, d, closes[:5], "next day" in closes)))
            for od, a, b in OPENED.get(site, []):
                if od == d:
                    out.append((to_utc(site, d, a), to_utc(site, d, b)))
            day += dt.timedelta(days=1)
        return out

    def seconds_to_juniper(self, head):
        """from this head, if no block is late"""
        total = 0
        for i, (first, period) in enumerate(self.periods):
            last = self.periods[i + 1][0] if i + 1 < len(self.periods) else self.juniper
            total += max(0, min(last, self.juniper) - max(first, head)) * period
        return total


def settlement_runs(a, b):
    """22:00 to 23:30 Mountain, Monday to Friday, overlapping a..b"""
    day = a.date() - dt.timedelta(days=2)
    while day <= b.date():
        if day.weekday() < 5:
            s, e = to_utc("SLC1", day.isoformat(), "22:00"), to_utc("SLC1", day.isoformat(), "23:30")
            if s < b and a < e:
                yield s, e
        day += dt.timedelta(days=1)


class Plan:
    def __init__(self, path, data):
        with open(path, newline="", encoding="utf-8-sig") as fh:
            rd = csv.DictReader(fh)
            if rd.fieldnames != COLUMNS:
                die(f"{path}: columns must be {', '.join(COLUMNS)}")
            self.rows = list(rd)
        with open(path, "rb") as fh:
            self.sha = hashlib.sha256(fh.read()).hexdigest()
        self.by_id = {}
        for r in self.rows:
            b = r["booking"]
            if not b or b in self.by_id:
                die(f"plan: booking '{b}' is empty or used twice")
            verb, _, r["arg"] = r["action"].partition(":")
            r["reserve"] = verb.endswith("-reserve")
            r["verb"] = verb[:-8] if r["reserve"] else verb
            r["booked"] = r["verb"] in BOOKED
            if r["verb"] not in BOOKED | STEPS:
                die(f"plan: {b} has unknown action {r['action']}")
            kind, _, pool = r["node"].partition(":")
            if not (r["node"] in data.nodes or r["node"] == "fleet" or (kind == "pool" and pool in data.pools)):
                die(f"plan: {b} names unknown node {r['node']}")
            if r["verb"] == "move-signer" and r["arg"] not in data.nodes:
                die(f"plan: {b} moves the signer to unknown node {r['arg']}")
            try:
                r["start"], r["end"] = utc(r["start_utc"]), utc(r["end_utc"])
            except ValueError:
                die(f"plan: {b} has a time that is not like 2026-06-17T05:30:00Z")
            if r["end"] <= r["start"]:
                die(f"plan: {b} ends before it starts")
            r["digests"] = [d for d in r["image_digest"].split(";") if d]
            r["deps"] = r["depends_on"].split()
            self.by_id[b] = r
        for r in self.rows:
            for tok in r["deps"]:
                for d in tok.lstrip("!").split("|"):
                    if d not in self.by_id:
                        die(f"plan: {r['booking']} depends on {d}, which is not in the plan")


class Held(Exception):
    pass


class Controller:
    def __init__(self, a, data, plan, ctlmod):
        self.a, self.d, self.p, self.nc = a, data, plan, ctlmod
        self.path, self.logpath = a.state, a.log
        self.fleet_path = os.path.splitext(a.state)[0] + ".fleet.json"
        self.s = self.saved = None
        self.rehearsal = "rehearsal build" in (ctlmod.__doc__ or "")

    # ------------------------------------------------------------ state and log
    def open(self):
        fresh = not os.path.exists(self.path)
        if fresh:
            if os.path.exists(self.fleet_path):
                die(f"{self.fleet_path} exists but {self.path} does not. To start over, delete it and the log.")
            self.s = dict(version=1, plan_sha=self.p.sha, faults=self.a.faults, seq=0, outbox=[], rows={}, holds=[],
                          soak={}, redirects={}, last_job=0, change=None)
            self.save()
        else:
            with open(self.path, encoding="utf-8") as fh:
                self.s = json.load(fh)
            self.mend_log()
            if self.s.get("finished"):
                self.commit()
                print(f"This run finished at {self.s['finished']}. Nothing to do.")
                return False
        self.f = self.nc.Fleet(self.fleet_path, self.a.faults)
        self.tick_clock()
        if self.s["change"] is None:
            head = self.f.head()["head"]
            first = self.now + dt.timedelta(seconds=self.d.seconds_to_juniper(head))
            self.s["change"] = dict(started=iso(self.now), head=head, juniper_block=self.d.juniper,
                                    earliest_juniper=iso(first), releases=[])
            self.log("-", "-", "controller", "started", plan_sha256=self.p.sha, faults=self.a.faults, head=head,
                     earliest_juniper=iso(first), no_bookings_from=iso(first - dt.timedelta(hours=FREEZE_H)))
        else:
            self.log("-", "-", "controller", "resumed", in_progress=[b for b, r in self.s["rows"].items()
                                                                       if r["status"] == "active"])
            if self.s["plan_sha"] != self.p.sha:
                self.s["plan_sha"] = self.p.sha
                self.log("-", "-", "plan", "changed", plan_sha256=self.p.sha)
        self.first_juniper = utc(self.s["change"]["earliest_juniper"])
        self.commit()
        return True

    def save(self):
        text = json.dumps(self.s)
        if text == self.saved:
            return
        tmp = self.path + ".tmp"
        with open(tmp, "w", encoding="utf-8") as fh:
            fh.write(text)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp, self.path)
        self.saved = text

    def commit(self):
        """State first, then log. Lines written to state but not to the log are added by mend_log at the next start."""
        self.save()
        if self.s["outbox"]:
            with open(self.logpath, "a", encoding="utf-8") as fh:
                fh.write("".join(json.dumps(e) + "\n" for e in self.s["outbox"]))
                fh.flush()
                os.fsync(fh.fileno())
            self.s["outbox"] = []

    def mend_log(self):
        last = 0
        if os.path.exists(self.logpath):
            with open(self.logpath, "rb+") as fh:
                data = fh.read()
                keep = data.rfind(b"\n") + 1
                if keep != len(data):
                    fh.truncate(keep)                       # half a line from the kill; it is in the outbox
                if keep:
                    last = json.loads(data[:keep].splitlines()[-1])["seq"]
        self.s["outbox"] = [e for e in self.s["outbox"] if e["seq"] > last]

    def log(self, booking, node, action, result, **detail):
        self.s["seq"] += 1
        e = dict(time=iso(self.now), booking=booking, node=node, action=action, result=result)
        e.update({k: v for k, v in detail.items() if v is not None})
        e["seq"] = self.s["seq"]
        self.s["outbox"].append(e)

    def tick_clock(self):
        self.now = utc(self.f.clock()["utc"])

    def alert(self, text):
        print(f"{iso(self.now)} {text}", file=sys.stderr)

    # ------------------------------------------------------------ reading nodes
    def status(self, node, tries=3):
        for i in range(tries):
            try:
                return self.f.status(node)
            except self.nc.NoReply:
                self.log("-", node, "status", "no_reply", attempt=i + 1)
        return None

    def follows(self, st, head):
        return bool(st) and st["container"] == "running" and abs(head - (st["height"] or 0)) <= NEAR

    def job_number(self, jid):
        return int(re.sub(r"\D", "", jid))

    def find_job(self, node, command, after):
        """newest job of this kind on the node since job number `after`. Used when a reply was lost."""
        found, n = None, after + 1
        while True:
            try:
                j = self.f.job(f"J{n:04d}")
            except self.nc.NodectlError:
                return found
            if j["node"] == node and j["command"] == command:
                found = j["id"]
            n += 1

    # ------------------------------------------------------------ times (Appendix A)
    def minutes(self, row, stopped=False, where=None):
        """(forward, back-out) minutes for a booking"""
        if row["verb"] == "move-signer":
            return 10 + WATCH, START
        f = self.d.facts[row["node"]]
        stop = 0 if stopped else STOP
        if f["role"] == "archive":
            return stop + SWAP + START + WATCH, STOP + SWAP + START
        where = where or self.copy_where(f["db_gb"], f["db_volume_free_gb"])
        cp = self.copy_minutes(row["node"], where)
        conv = sum(self.convert_minutes(row["node"], d) for d in row["digests"])
        return stop + cp + conv + START + WATCH, STOP + cp + START

    @staticmethod
    def copy_where(db, free):
        return "local" if free >= 1.3 * db else "bucket"

    def copy_minutes(self, node, where):
        f = self.d.facts[node]
        return f["db_gb"] / (COPY[f["disk_class"]] if where == "local" else f["link_mbps"] * 0.45) * 60

    def convert_minutes(self, node, digest):
        f = self.d.facts[node]
        schema = 7 if digest == self.d.images["4.9.6", f["arch"]] else 8
        return f["db_gb"] / CONVERT[schema][f["disk_class"]] * 60

    # ------------------------------------------------------------ the gate (9.3)
    def calendar(self, row, signing):
        """4.1, 4.2, 6.3, 10.2 and 9.2: what can be told from the plan and the calendar alone"""
        no, n, info = [], row["node"], self.d.nodes[row["node"]]
        a, b = row["start"], row["end"]
        if not any(o <= a and b <= c for o, c in self.d.windows[info["site"]]):
            no.append(f"4.1 not inside one window of {info['site']}")
        fwd, back = self.minutes(row)
        need = math.ceil(round((fwd + back) / 5, 6)) * 5
        if (b - a) < mins(need):
            no.append(f"4.2 booking is {(b - a).total_seconds() / 60:.0f} min, Appendix A needs {fwd + back:.1f}, so {need}")
        if signing:
            for s, e in settlement_runs(a, b):
                no.append(f"6.3 overlaps the settlement run {iso(s)} to {iso(e)}")
        if a < self.first_juniper and b > self.first_juniper - dt.timedelta(hours=FREEZE_H):
            no.append(f"10.2 inside the {FREEZE_H} h before the earliest Juniper time {iso(self.first_juniper)}")
        if row["verb"] != "move-signer":
            arch = self.d.facts[n]["arch"]
            want = [self.d.images.get((row["to_release"], arch))]
            if row["from_release"].startswith("4.7") and row["to_release"].startswith("5."):
                want.insert(0, self.d.images["4.9.6", arch])
            if row["digests"] != want:
                no.append(f"9.2 digests are not the {arch} images of the conversions {row['from_release']} needs")
        return no

    def depends(self, row):
        """(state, text) where state is ok | wait | never | not_needed"""
        for tok in row["deps"]:
            ids = tok.lstrip("!").split("|")
            states = [self.row(i)["status"] for i in ids]
            if tok[0] == "!":
                if "ok" in states:
                    return "not_needed", f"{tok[1:]} succeeded"
                if not all(s in OVER for s in states):
                    return "wait", f"{tok[1:]} has not finished"
            elif "ok" not in states:
                if all(s in OVER for s in states):
                    return "never", f"{tok} did not succeed"
                return "wait", f"{tok} has not finished"
        return "ok", ""

    def open_bookings(self, but=None):
        """bookings whose time is running now, finished early or not"""
        for r in self.p.rows:
            if r["booked"] and r is not but and "steps" in self.row(r["booking"]):
                if self.row(r["booking"])["status"] == "active" or r["start"] <= self.now < r["end"]:
                    yield r

    def signers(self, head):
        """{validator address: (node, building)} for validators whose signatures count now"""
        out, live = {}, set(self.f.validators()["validators"])
        for n, d in self.d.nodes.items():
            if d["role"] != "validator":
                continue
            st = self.status(n)
            addr = (st or {}).get("validator_address")
            if addr in live and st["signing"] and self.follows(st, head):
                if self.now >= self.first_juniper and not st["release"].startswith("5."):
                    continue
                out[addr] = (n, d["building"])
        return out, len(live)

    def blocks_margin(self, head, taking=None):
        """6.1: with every open booking and `taking` out, what is left after the worst building goes as well"""
        signing, size = self.signers(head)
        quorum = math.ceil(2 * size / 3)
        out = {self.d.facts[r["node"]].get("validator_address") for r in self.open_bookings() if self.row(r["booking"])["sign"]}
        if taking:
            out.add(self.d.facts[taking].get("validator_address"))
        left = {a: v for a, v in signing.items() if a not in out}
        sites = sorted({d["building"] for d in self.d.nodes.values()})
        worst = min(sites, key=lambda b: sum(v[1] != b for v in left.values()))
        after = sum(v[1] != worst for v in left.values())
        return dict(set_size=size, quorum=quorum, signing=len(left), worst_building=worst, left_without_it=after)

    def pool_state(self, pool, without=None):
        """(members serving, members) once `without` and any open bookings are taken out"""
        busy = {r["node"] for r in self.open_bookings()} | {without}
        members = self.d.pools[pool]
        return sum(1 for n in members if n not in busy and (self.status(n) or {}).get("serving")), len(members)

    def pool_ok(self, pool, without=None):
        up, size = self.pool_state(pool, without)
        if 2 * up >= size:
            return True, f"{pool}: {up} of {size} serving"
        target = self.s["redirects"].get(pool)
        if target:
            tu, ts = self.pool_state(target, without)
            if 2 * tu >= ts and target not in self.s["redirects"]:
                return True, f"{pool} redirected to {target}: {tu} of {ts} serving"
            return False, f"{pool} is redirected to {target}, which has {tu} of {ts} serving"
        return False, f"{pool} would have {up} of {size} serving and is not redirected"

    def gate(self, row):
        """Returns (reasons that may pass with time, reasons that will not, figures for the log)"""
        soft, hard, fig = [], [], {}
        n, info = row["node"], self.d.nodes[row["node"]]
        for h in self.s["holds"]:
            if info["role"] == "validator" and not h["released"]:
                soft.append(f"9.5 hold from {h['booking']} ({h['node']}) is not released")
        dep, why = self.depends(row)
        if dep != "ok":
            (soft if dep == "wait" else hard).append(f"depends_on: {why}")
        head, st = self.f.head()["head"], self.status(n)
        if st is None:
            return soft + [f"{n} does not answer"], hard, fig
        addr = st["validator_address"]
        in_set = addr in self.f.validators()["validators"]
        mate = any(self.d.facts[o].get("validator_address") == addr and (self.status(o) or {}).get("signing")
                   for o in self.d.nodes if o != n) if addr else False
        signs = bool(addr) and in_set and not mate          # its key is, or should be, signing from this node
        fig["signs"] = signs
        hard += self.calendar(row, signs)
        if row["booked"] and st["job"]:
            soft.append(f"{n} is busy with {st['job']}")
        if st["container"] != "running" and any(self.row(x["booking"])["status"] == "down" for x in self.p.rows if x["node"] == n):
            hard.append(f"{n} could not be backed out earlier and is still stopped: a person has to put it right first")
        if st["container"] == "running" and not self.follows(st, head):
            soft.append(f"{n} is not following the chain (height {st['height']}, head {head})")
        if st["container"] != "running" and st["height"] >= self.d.juniper and not st["release"].startswith("5."):
            hard.append(f"{n} was stopped at {st['height']}, past Juniper, on {st['release']}: it needs a resync")

        if row["verb"] == "move-signer":
            o = self.status(row["arg"])
            if not (self.follows(o, head) and o["release"].startswith("5.") and o["validator_address"] == addr):
                hard.append(f"{row['arg']} is not following the chain on 5.2.1 with the same key")
            if not signs:
                hard.append(f"{n} is not the signing node of the pair")
        else:
            if st["release"] != row["from_release"]:
                hard.append(f"{n} is on {st['release']}, plan says {row['from_release']}")
            missing = [d[:19] for d in row["digests"] if d not in st["staged"]]
            if missing:
                soft.append(f"image not staged: {', '.join(missing)}")
            soak = self.s["soak"].get(info["role"])
            if row["to_release"] not in self.s["change"]["releases"]:           # new to the network: 4.4
                others = [r["booking"] for r in self.open_bookings(row)
                          if self.d.nodes[r["node"]]["role"] == info["role"] and r["to_release"] == row["to_release"]]
                if soak and soak["node"] != n:
                    first = self.status(soak["node"])
                    if not (self.follows(first, head) and first["release"] == row["to_release"]):
                        soft.append(f"4.4 {soak['node']} is no longer running {row['to_release']} in good order")
                    elif utc(soak["since"]) + dt.timedelta(hours=SOAK_H) > self.now:
                        soft.append(f"4.4 {row['to_release']} has run on {soak['node']} since {soak['since']}, not yet {SOAK_H} h")
                elif not soak and others:
                    soft.append(f"4.4 first {info['role']} on {row['to_release']} is still in booking {others[0]}")
            if row["verb"] == "changeover":
                if (st["spare_prepared"] or {}).get("release") != row["to_release"]:
                    soft.append("no converted copy on the spare volume")
            else:
                db = self.d.facts[n]["db_gb"]
                old = st["rollback_copy"]["gb"] if (st["rollback_copy"] or {}).get("where") == "local" else 0
                free = st["db_volume_free_gb"] + old
                fig["copy_to"] = self.copy_where(db, free)
                fig["free_gb"] = round(free, 1)
                if free - (db if fig["copy_to"] == "local" else 0) < 0.3 * db:
                    soft.append(f"5.1 {free:.0f} GB free, conversion needs {0.3 * db:.1f} GB")
        fwd, back = self.minutes(row, st["container"] != "running", fig.get("copy_to"))
        fig["needs_min"] = round(fwd + back, 1)
        if self.now + mins(fwd + back) > row["end"]:
            hard.append(f"4.2 {fwd + back:.2f} min needed, {(row['end'] - self.now).total_seconds() / 60:.2f} left in the booking")

        if signs:
            m = self.blocks_margin(head, n)
            fig["6.1"] = m
            if not st["signing"]:
                fig["already_out"] = True                   # nothing more is taken out; the booking brings it back
            elif m["left_without_it"] < m["quorum"]:
                soft.append(f"6.1 with {n} out and {m['worst_building']} lost, {m['left_without_it']} validators sign; "
                            f"{m['quorum']} of {m['set_size']} are needed")
        if info["role"] == "bootnode":
            busy = {r["node"] for r in self.open_bookings()}
            up = sum(1 for o, d in self.d.nodes.items() if d["role"] == "bootnode" and o != n and o not in busy
                     and self.follows(self.status(o), head))
            fig["other_bootnodes_up"] = up
            if up < 2:
                soft.append(f"6.4 {up} other bootnodes up, 2 needed")
        if info["pool"]:
            good, text = self.pool_ok(info["pool"], n)
            fig["pool"] = text
            for other, target in self.s["redirects"].items():               # this pool may be carrying another
                if target == info["pool"] and good:
                    up, size = self.pool_state(target, n)
                    if 2 * up < size:
                        good, text = False, f"{target} also carries {other} and would have {up} of {size} serving"
            if not good:
                soft.append(f"7.1 {text}")
        return soft, hard, fig

    # ------------------------------------------------------------ rows
    def row(self, b):
        return self.s["rows"].setdefault(b, {"status": "pending"})

    def start_row(self, row):
        """start, refuse, skip or leave waiting. Returns the next time to look, or None."""
        b, r = row["booking"], self.row(row["booking"])
        dep, why = self.depends(row)
        if dep == "not_needed":
            r["status"] = "not_needed"
            self.log(b, row["node"], row["action"], "not_needed", reason=why)
            return None
        if not row["booked"]:
            if dep == "never":
                r["status"] = "skipped"
                self.log(b, row["node"], row["action"], "skipped", reason=why)
                return None
            if dep == "wait" or (row["node"] in self.d.nodes and (self.status(row["node"]) or {"job": 1})["job"]):
                return self.now + mins(1)
            r.update(status="active", steps=self.step_list(row), i=0, mode="step", began=iso(self.now))
            return self.now
        soft, hard, fig = self.gate(row)
        if hard:
            r["status"] = "refused"
            self.log(b, row["node"], "gate", "refused", reasons=soft + hard)
            self.alert(f"{b} {row['node']} refused: {'; '.join(soft + hard)}")
            return None
        if soft:
            if r.get("waiting") != soft:
                r["waiting"] = soft
                self.log(b, row["node"], "gate", "waiting", reasons=soft)
            held = [x for x in soft if x.startswith("9.5")]
            if held and self.rehearsal:
                raise Held(f"{b} {row['node']} is due. {held[0][4:]}.")
            return self.now + mins(1)
        signs = fig.pop("signs")
        r.pop("waiting", None)
        r.update(status="active", mode="forward", i=0, began=iso(self.now), sign=signs, where=fig.get("copy_to"),
                 served=self.d.nodes[row["node"]]["role"] == "rpc", converted=False)
        self.log(b, row["node"], "gate", "passed", **fig)
        r["steps"] = self.booking_list(row, r)
        return self.now

    def booking_list(self, row, r):
        n, steps = row["node"], []
        if row["verb"] == "move-signer":
            o = row["arg"]
            return [dict(do="stop", node=n, est=STOP), dict(do="signer_on", node=o, est=0),
                    dict(do="watch", node=o, est=WATCH, sign=True, release="5.2.1"),
                    dict(do="start", node=n, est=0, sign=False, extra=True),
                    dict(do="verify", node=n, est=0, release=self.d.facts[n]["release"], sign=False, extra=True)]
        to = row["to_release"]
        new = to.startswith("5.")
        if r["served"]:
            steps.append(dict(do="drain", node=n, est=0))
        steps.append(dict(do="stop", node=n, est=STOP))
        if row["verb"] == "changeover":
            steps.append(dict(do="swap", node=n, est=SWAP, wants=to))
        else:
            steps.append(dict(do="copy", node=n, where=r["where"], est=self.copy_minutes(n, r["where"])))
            for d in row["digests"]:
                steps.append(dict(do="migrate", node=n, digest=d, est=self.convert_minutes(n, d)))
        steps.append(dict(do="start", node=n, est=START, sign=r["sign"] and not new))
        steps.append(dict(do="verify", node=n, est=0, release=to, sign=r["sign"] and not new))
        if r["sign"] and new:
            steps.append(dict(do="signer_on", node=n, est=0))
        if r["served"]:
            steps.append(dict(do="undrain", node=n, est=0))
        steps.append(dict(do="watch", node=n, est=WATCH, release=to, sign=r["sign"]))
        return steps

    def backout_list(self, row, r):
        n, st = row["node"], self.status(row["node"])
        if row["verb"] == "move-signer":
            return [dict(do="signer_off", node=row["arg"]), dict(do="start", node=n, sign=True),
                    dict(do="verify", node=n, release=self.d.facts[n]["release"], sign=True)]
        old, steps = row["from_release"], []
        if r["converted"]:
            steps.append(dict(do="stop", node=n))
            steps.append(dict(do="swap", node=n, wants=old) if row["verb"] == "changeover" else dict(do="restore", node=n))
            if not old.startswith("5.") and (self.now >= self.first_juniper or self.f.head()["head"] >= self.d.juniper):
                r["left_stopped"] = True
                return steps
        elif st and st["container"] != "running" and self.now >= self.first_juniper:
            r["left_stopped"] = True
            return steps
        steps += [dict(do="start", node=n, sign=r["sign"]), dict(do="verify", node=n, release=old, sign=r["sign"])]
        if r["served"]:
            steps.append(dict(do="undrain", node=n))
        return steps

    def step_list(self, row):
        v, n, a = row["verb"], row["node"], row["arg"]
        if v in ("stage", "prepare"):
            return [dict(do=v, node=n, digest=row["digests"][0])]
        if v == "push-config":
            return [dict(do="push_config", node=n, file=a)]
        if v == "vote-remove":
            return [dict(do="vote", node=n, address=a)]
        if v == "check-set":
            return [dict(do="check_set", node=n, address=a)]
        if v == "redirect":
            return [dict(do="redirect", node=n, pool=n.split(":")[1], target=a)]
        if v == "stop-below-milestone":
            return self.protect(n)
        if v == "stop-stragglers":
            steps = []
            for o in sorted(self.d.nodes, key=lambda x: self.d.nodes[x]["role"] == "validator"):
                st = self.status(o)
                if st and st["container"] == "running" and not st["release"].startswith("5."):
                    steps += self.protect(o)
            self.log(row["booking"], "fleet", v, "found", nodes=sorted({x["node"] for x in steps}))
            return steps
        return [dict(do=v.replace("-", "_"), node=n)]

    def protect(self, n):
        pool = self.d.nodes[n]["pool"]
        steps = [dict(do="redirect_if_needed", node=n, pool=pool), dict(do="drain", node=n)] if pool else []
        if self.d.nodes[n]["role"] == "validator":
            steps = [dict(do="enough_left", node=n)]
        return steps + [dict(do="stop", node=n), dict(do="stopped_below", node=n)]

    # ------------------------------------------------------------ running a row
    def work(self, row):
        """take a row as far as it will go now. Returns when to look again, or None when it is over."""
        r = self.row(row["booking"])
        while r["status"] == "active":
            if r["i"] >= len(r["steps"]):
                self.close(row, r)
                break
            st = r["steps"][r["i"]]
            if r["mode"] == "forward" and not st.get("extra") and "s" not in st:
                late = self.too_late(row, r)
                if late:
                    self.fail(row, r, st, late)
                    self.commit()
                    continue
            out, arg = self.step(row, r, st)
            if out == "wait":
                self.commit()
                return arg
            if out == "done":
                r["i"] += 1
            else:
                self.fail(row, r, st, arg)
            self.commit()
        self.commit()
        return None

    def too_late(self, row, r):
        """can the rest of the booking, and a full back-out after it, still fit?"""
        left = 0
        for st in r["steps"][r["i"]:]:
            if st["do"] == "stop" and (self.status(st["node"]) or {}).get("container") == "stopped":
                continue
            left += st.get("est", 0)
            if st["do"] == "watch" and "up_at" in r:
                left -= min(WATCH, (self.now - utc(r["up_at"])).total_seconds() / 60)
        back = self.minutes(row, False, r.get("where"))[1]
        if self.now + mins(left + back) > row["end"] + mins(LATE if r["converted"] else 0):
            return f"{left:.1f} min to finish and {back:.1f} to back out do not fit before {row['end_utc']}"
        return None

    def last_call(self, row, r):
        """latest moment at which a back-out still ends inside the booking"""
        return row["end"] + mins(LATE) - mins(self.minutes(row, False, r.get("where"))[1])

    def fail(self, row, r, st, why):
        b, n = row["booking"], st["node"]
        st["fails"] = st.get("fails", 0) + 1
        again = lambda: [st.pop(k, None) for k in ("s", "job", "obs", "due", "after")]
        if st.get("extra"):
            self.log(b, n, st["do"], "warning", error=why, note="the booking itself has succeeded; the spare needs a look")
            self.alert(f"{b} {n}: {st['do']} failed after the signer had moved: {why}")
            r["i"] = len(r["steps"])
            return
        if r["mode"] == "step":
            if st["fails"] < 3 and st["do"] in ("stage", "prepare", "stop", "push_config", "vote", "drain", "redirect"):
                self.log(b, n, st["do"], "retry", error=why, attempt=st["fails"] + 1)
                again()
                return

… (the rest is in the original file)
```
