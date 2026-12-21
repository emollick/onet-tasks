# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## NCS-014\_network\_change\_standard.docx

[Open the file](inputs/NCS-014_network_change_standard.docx) · Word document, 39 KB

**NCS-014 Network Change Standard**

Great Basin Interline Exchange, Network Operations. Revision 6, 17 February 2026. Owner: Austin Bishop, Network Duty Lead. Approved: George King, Director of Network Operations.

#### 1 Scope

1.1 This standard covers planned changes to any node of the Waybill network, whoever owns the site. It applies to software releases, configuration and hosts.

1.2 Security emergencies are handled under NCS-009.

#### 2 Terms

2.1 Booking: the block of time reserved for one change to one node, from the first stop to the end of the time kept for backing out.

2.2 Validator: a node that holds a validator key. Signing validator: one whose signatures count towards blocks.

2.3 Window: a period in which a site has agreed to changes. Windows are kept in the fleet register in the local time of the site.

#### 3 Authority and notice

3.1 The Director of Network Operations approves changes. The Duty Lead runs them.

3.2 Sites get five working days' notice. Only the site can open a window or lengthen one.

3.3 A validator is voted into or out of the set only under a council resolution that gives its address. Once the resolution is in force the votes can be cast at any hour. They are not bookings.

#### 4 Bookings

4.1 A booking starts and ends inside one window of the site. It does not carry over from one window to the next.

4.2 A booking is long enough for the change to be made, watched, found wrong and fully backed out. Its length is worked out from Appendix A and rounded up to the next five minutes.

4.3 Pulling images, sending files and preparing a second volume on a running node need no booking. Nor does stopping a node, draining it or redirecting a pool when the Duty Lead judges it necessary to protect the node or its users.

4.4 A release that is new to the network runs for 48 hours on one node of each role before a second node of that role is booked. The 48 hours start at the end of the watch. The roles are validator, bootnode, rpc and archive.

#### 5 Rollback copies

5.1 A copy of the database is taken with the node stopped, before any conversion. It is kept on the node's own volume or in the regional bucket until the change is closed.

5.2 Converting two schemas in one booking needs one copy, taken before the first.

#### 6 Keeping blocks coming

6.1 At every moment of a change, and until it is closed, the network must be able to lose any one building with everything in it and still produce blocks.

6.2 For 6.1 a signing validator counts as out of service for the whole of its booking, including the time kept for backing out, and at any other time when its signatures would not count.

6.3 The settlement run is 22:00 to 23:30 Mountain time, Monday to Friday. No booking of a signing validator may overlap it.

6.4 Two bootnodes must be up at all times.

6.5 Nobody may waive 6.1 for planned work.

#### 7 Read pools

7.1 At least half the nodes of a pool must be serving at all times. If a booking would leave fewer, the pool is redirected first and put back afterwards.

7.2 A node is drained before it is stopped.

#### 8 Records

8.1 The change record states the order of work, the risks that remain and the state in which the network is left.

8.2 Bookings are listed in UTC and in the local time of the site.

#### 9 Automation

9.1 Anything that changes nodes without a person at the keyboard meets this section.

9.2 Images are named by digest.

9.3 The controller checks for itself, before a node is taken out, that sections 4, 6 and 7 hold. It refuses the booking if they do not, and says why.

9.4 A node goes back into service only when the controller has shown that it follows the chain.

9.5 A failed change is backed out inside its booking. When a validator fails, no other validator booking starts until the Duty Lead releases the hold.

9.6 The controller can be killed at any point and started again without repeating or losing a step.

9.7 Every action is logged as one line of JSON with the time in UTC, the booking, the node, the action and the result.

#### 10 Milestones

10.1 A milestone block is set by the council. Moving one takes a resolution, 30 days' notice and a new genesis file on every node.

10.2 No node is booked in the 24 hours before the earliest time at which a milestone block can be reached. The earliest time is worked out as if nothing slows the chain from the start of the change onwards.

10.3 After a milestone, bookings go on in the ordinary way.

#### Appendix A Times for bookings

| **Step**                                 | **Time**                                                                                           |
|------------------------------------------|----------------------------------------------------------------------------------------------------|
| Drain and stop                           | 5 min                                                                                              |
| Rollback copy to own volume              | Database size at 500 GB/h (NVMe) or 250 GB/h (SATA SSD)                                            |
| Rollback copy to regional bucket         | Database size at 0.45 GB/h for each Mbps of the node's link                                        |
| Conversion                               | Database size at the publisher's rate for the disk. Add the conversions together if there are two. |
| Start and catch up                       | 10 min                                                                                             |
| Watch                                    | 15 min                                                                                             |
| Back-out: stop, put back the copy, start | 5 min, plus the copy time again, plus 10 min                                                       |
| Archive changeover to a prepared volume  | 5 stop, 5 changeover, 10 start, 15 watch, then 20 to back out                                      |
| Moving the signer between paired nodes   | 10 min, 15 watch, 10 to back out                                                                   |

#### Revision history

| **Rev** | **Date**    | **Change**                                                       |
|---------|-------------|------------------------------------------------------------------|
| 6       | 17 Feb 2026 | 4.4 raised from 24 to 48 hours. 6.1 now says building, was site. |
| 5       | 2 Sep 2025  | Section 9 added.                                                 |
| 4       | 11 Jun 2025 | Settlement run moved to 22:00.                                   |
| 3       | 19 Mar 2025 | Bucket copies allowed.                                           |

## chain\_capture\_20260605.json

[Open the file](inputs/chain_capture_20260605.json) · JSON data, 223 KB

```
{
 "captured_by": "ogarcia",
 "captured_from": "rpc-slc-01",
 "captured_at": "2026-06-05T15:00:04Z",
 "latest": {
  "method": "eth_getBlockByNumber",
  "params": [
   "latest",
   false
  ],
  "result": {
   "number": "0x7f9398",
   "timestamp": "0x6a22e470",
   "miner": "0xe02210ac158dcacccd57c6cdcf69f13182ad3d53"
  }
 },
 "validators_at_head": {
  "method": "qbft_getValidatorsByBlockNumber",
  "params": [
   "latest"
  ],
  "result": [
   "0x0b1b5e5ea41380139d41507e52698165948614da",
   "0x11a08e432851573ab364c71cd23d374792e907a7",
   "0x26b1bd0838f85a1f3d37ef0dc46ff6d84553c88f",
   "0x2ccb6777aa79d164d91525f276362264fad73242",
   "0x375cc28aad94cdcea5c150dd528f81b922b3b524",
   "0x670daf3242dcedbc6ae9595c9e1cefc543efe8f2",
   "0x7cad32d4e431d818942a7eadc9176ac8438ba323",
   "0x8551722040ae428b221d0ddb8bac48d47579b7ef",
   "0x9d78a407ae08c47c52e68106fc058121d2e06ff9",
   "0xcea99a777241fa05ae193f0d53920c433ea1c6bb",
   "0xd82633a419e873d25b1aade0a78d7931f0971b66",
   "0xda1392d744cc08a0cd2e9d032e3a88ec52efaa27",
   "0xe02210ac158dcacccd57c6cdcf69f13182ad3d53",
   "0xf94dac0d44aba1a0dae716f7715f93930a9ecead"
  ]
 },
 "signer_metrics": {
  "method": "qbft_getSignerMetrics",
  "params": [
   "0x7f87e1",
   "latest"
  ],
  "result": [
   {
    "address": "0x0b1b5e5ea41380139d41507e52698165948614da",
    "proposedBlockCount": "0xe6",
    "lastProposedBlockNumber": "0x7f938d"
   },
   {
    "address": "0x11a08e432851573ab364c71cd23d374792e907a7",
    "proposedBlockCount": "0x0",
    "lastProposedBlockNumber": "0x0"
   },
   {
    "address": "0x26b1bd0838f85a1f3d37ef0dc46ff6d84553c88f",
    "proposedBlockCount": "0xe6",
    "lastProposedBlockNumber": "0x7f938e"
   },
   {
    "address": "0x2ccb6777aa79d164d91525f276362264fad73242",
    "proposedBlockCount": "0xe7",
    "lastProposedBlockNumber": "0x7f938f"
   },
   {
    "address": "0x375cc28aad94cdcea5c150dd528f81b922b3b524",
    "proposedBlockCount": "0xe7",
    "lastProposedBlockNumber": "0x7f9390"
   },
   {
    "address": "0x670daf3242dcedbc6ae9595c9e1cefc543efe8f2",
    "proposedBlockCount": "0xe7",
    "lastProposedBlockNumber": "0x7f9391"
   },
   {
    "address": "0x7cad32d4e431d818942a7eadc9176ac8438ba323",
    "proposedBlockCount": "0xe7",
    "lastProposedBlockNumber": "0x7f9392"
   },
   {
    "address": "0x8551722040ae428b221d0ddb8bac48d47579b7ef",
    "proposedBlockCount": "0xe7",
    "lastProposedBlockNumber": "0x7f9393"
   },
   {
    "address": "0x9d78a407ae08c47c52e68106fc058121d2e06ff9",
    "proposedBlockCount": "0xe7",
    "lastProposedBlockNumber": "0x7f9394"
   },
   {
    "address": "0xcea99a777241fa05ae193f0d53920c433ea1c6bb",
    "proposedBlockCount": "0xe7",
    "lastProposedBlockNumber": "0x7f9395"
   },
   {
    "address": "0xd82633a419e873d25b1aade0a78d7931f0971b66",
    "proposedBlockCount": "0xe7",
    "lastProposedBlockNumber": "0x7f9396"
   },
   {
    "address": "0xda1392d744cc08a0cd2e9d032e3a88ec52efaa27",
    "proposedBlockCount": "0xe7",
    "lastProposedBlockNumber": "0x7f9397"
   },
   {
    "address": "0xe02210ac158dcacccd57c6cdcf69f13182ad3d53",
    "proposedBlockCount": "0xe7",
    "lastProposedBlockNumber": "0x7f9398"
   },
   {
    "address": "0xf94dac0d44aba1a0dae716f7715f93930a9ecead",
    "proposedBlockCount": "0xe6",
    "lastProposedBlockNumber": "0x7f938c"
   }
  ]
 },
 "pending_votes": {
  "method": "qbft_getPendingVotes",
  "params": [],
  "result": {}
 },
 "headers": {
  "columns": [
   "number",
   "timestamp",
   "proposer",
   "round"
  ],
  "rows": [
   [8357857, 1780654305, "0x2ccb6777aa79d164d91525f276362264fad73242", 0],
   [8357858, 1780654310, "0x375cc28aad94cdcea5c150dd528f81b922b3b524", 0],
   [8357859, 1780654315, "0x670daf3242dcedbc6ae9595c9e1cefc543efe8f2", 0],
   [8357860, 1780654320, "0x7cad32d4e431d818942a7eadc9176ac8438ba323", 0],
   [8357861, 1780654325, "0x8551722040ae428b221d0ddb8bac48d47579b7ef", 0],
   [8357862, 1780654330, "0x9d78a407ae08c47c52e68106fc058121d2e06ff9", 0],
   [8357863, 1780654335, "0xcea99a777241fa05ae193f0d53920c433ea1c6bb", 0],
   [8357864, 1780654340, "0xd82633a419e873d25b1aade0a78d7931f0971b66", 0],
   [8357865, 1780654345, "0xda1392d744cc08a0cd2e9d032e3a88ec52efaa27", 0],
   [8357866, 1780654350, "0xe02210ac158dcacccd57c6cdcf69f13182ad3d53", 0],
   [8357867, 1780654355, "0xf94dac0d44aba1a0dae716f7715f93930a9ecead", 0],
   [8357868, 1780654360, "0x0b1b5e5ea41380139d41507e52698165948614da", 0],
   [8357869, 1780654375, "0x26b1bd0838f85a1f3d37ef0dc46ff6d84553c88f", 1],
   [8357870, 1780654380, "0x2ccb6777aa79d164d91525f276362264fad73242", 0],
   [8357871, 1780654385, "0x375cc28aad94cdcea5c150dd528f81b922b3b524", 0],
   [8357872, 1780654390, "0x670daf3242dcedbc6ae9595c9e1cefc543efe8f2", 0],
   [8357873, 1780654395, "0x7cad32d4e431d818942a7eadc9176ac8438ba323", 0],
   [8357874, 1780654400, "0x8551722040ae428b221d0ddb8bac48d47579b7ef", 0],
   [8357875, 1780654405, "0x9d78a407ae08c47c52e68106fc058121d2e06ff9", 0],
   [8357876, 1780654410, "0xcea99a777241fa05ae193f0d53920c433ea1c6bb", 0],
   [8357877, 1780654415, "0xd82633a419e873d25b1aade0a78d7931f0971b66", 0],
   [8357878, 1780654420, "0xda1392d744cc08a0cd2e9d032e3a88ec52efaa27", 0],
   [8357879, 1780654425, "0xe02210ac158dcacccd57c6cdcf69f13182ad3d53", 0],
   [8357880, 1780654430, "0xf94dac0d44aba1a0dae716f7715f93930a9ecead", 0],
   [8357881, 1780654435, "0x0b1b5e5ea41380139d41507e52698165948614da", 0],
   [8357882, 1780654450, "0x26b1bd0838f85a1f3d37ef0dc46ff6d84553c88f", 1],
   [8357883, 1780654455, "0x2ccb6777aa79d164d91525f276362264fad73242", 0],
   [8357884, 1780654460, "0x375cc28aad94cdcea5c150dd528f81b922b3b524", 0],
   [8357885, 1780654465, "0x670daf3242dcedbc6ae9595c9e1cefc543efe8f2", 0],
   [8357886, 1780654470, "0x7cad32d4e431d818942a7eadc9176ac8438ba323", 0],
   [8357887, 1780654475, "0x8551722040ae428b221d0ddb8bac48d47579b7ef", 0],
   [8357888, 1780654480, "0x9d78a407ae08c47c52e68106fc058121d2e06ff9", 0],
   [8357889, 1780654485, "0xcea99a777241fa05ae193f0d53920c433ea1c6bb", 0],
   [8357890, 1780654490, "0xd82633a419e873d25b1aade0a78d7931f0971b66", 0],
   [8357891, 1780654495, "0xda1392d744cc08a0cd2e9d032e3a88ec52efaa27", 0],
   [8357892, 1780654500, "0xe02210ac158dcacccd57c6cdcf69f13182ad3d53", 0],
   [8357893, 1780654505, "0xf94dac0d44aba1a0dae716f7715f93930a9ecead", 0],
   [8357894, 1780654510, "0x0b1b5e5ea41380139d41507e52698165948614da", 0],
   [8357895, 1780654525, "0x26b1bd0838f85a1f3d37ef0dc46ff6d84553c88f", 1],
   [8357896, 1780654530, "0x2ccb6777aa79d164d91525f276362264fad73242", 0],
   [8357897, 1780654535, "0x375cc28aad94cdcea5c150dd528f81b922b3b524", 0],
   [8357898, 1780654540, "0x670daf3242dcedbc6ae9595c9e1cefc543efe8f2", 0],
   [8357899, 1780654545, "0x7cad32d4e431d818942a7eadc9176ac8438ba323", 0],
   [8357900, 1780654550, "0x8551722040ae428b221d0ddb8bac48d47579b7ef", 0],
   [8357901, 1780654555, "0x9d78a407ae08c47c52e68106fc058121d2e06ff9", 0],
   [8357902, 1780654560, "0xcea99a777241fa05ae193f0d53920c433ea1c6bb", 0],
   [8357903, 1780654565, "0xd82633a419e873d25b1aade0a78d7931f0971b66", 0],
   [8357904, 1780654570, "0xda1392d744cc08a0cd2e9d032e3a88ec52efaa27", 0],
   [8357905, 1780654575, "0xe02210ac158dcacccd57c6cdcf69f13182ad3d53", 0],
   [8357906, 1780654580, "0xf94dac0d44aba1a0dae716f7715f93930a9ecead", 0],
   [8357907, 1780654585, "0x0b1b5e5ea41380139d41507e52698165948614da", 0],
   [8357908, 1780654600, "0x26b1bd0838f85a1f3d37ef0dc46ff6d84553c88f", 1],
   [8357909, 1780654605, "0x2ccb6777aa79d164d91525f276362264fad73242", 0],
   [8357910, 1780654610, "0x375cc28aad94cdcea5c150dd528f81b922b3b524", 0],
   [8357911, 1780654615, "0x670daf3242dcedbc6ae9595c9e1cefc543efe8f2", 0],
   [8357912, 1780654620, "0x7cad32d4e431d818942a7eadc9176ac8438ba323", 0],
   [8357913, 1780654625, "0x8551722040ae428b221d0ddb8bac48d47579b7ef", 0],
   [8357914, 1780654630, "0x9d78a407ae08c47c52e68106fc058121d2e06ff9", 0],
   [8357915, 1780654635, "0xcea99a777241fa05ae193f0d53920c433ea1c6bb", 0],
   [8357916, 1780654640, "0xd82633a419e873d25b1aade0a78d7931f0971b66", 0],
   [8357917, 1780654645, "0xda1392d744cc08a0cd2e9d032e3a88ec52efaa27", 0],
   [8357918, 1780654650, "0xe02210ac158dcacccd57c6cdcf69f13182ad3d53", 0],
   [8357919, 1780654655, "0xf94dac0d44aba1a0dae716f7715f93930a9ecead", 0],
   [8357920, 1780654660, "0x0b1b5e5ea41380139d41507e52698165948614da", 0],
   [8357921, 1780654675, "0x26b1bd0838f85a1f3d37ef0dc46ff6d84553c88f", 1],
   [8357922, 1780654680, "0x2ccb6777aa79d164d91525f276362264fad73242", 0],
   [8357923, 1780654685, "0x375cc28aad94cdcea5c150dd528f81b922b3b524", 0],
   [8357924, 1780654690, "0x670daf3242dcedbc6ae9595c9e1cefc543efe8f2", 0],
   [8357925, 1780654695, "0x7cad32d4e431d818942a7eadc9176ac8438ba323", 0],
   [8357926, 1780654700, "0x8551722040ae428b221d0ddb8bac48d47579b7ef", 0],
   [8357927, 1780654705, "0x9d78a407ae08c47c52e68106fc058121d2e06ff9", 0],
   [8357928, 1780654710, "0xcea99a777241fa05ae193f0d53920c433ea1c6bb", 0],
   [8357929, 1780654715, "0xd82633a419e873d25b1aade0a78d7931f0971b66", 0],
   [8357930, 1780654720, "0xda1392d744cc08a0cd2e9d032e3a88ec52efaa27", 0],
   [8357931, 1780654725, "0xe02210ac158dcacccd57c6cdcf69f13182ad3d53", 0],
   [8357932, 1780654730, "0xf94dac0d44aba1a0dae716f7715f93930a9ecead", 0],
   [8357933, 1780654735, "0x0b1b5e5ea41380139d41507e52698165948614da", 0],
   [8357934, 1780654750, "0x26b1bd0838f85a1f3d37ef0dc46ff6d84553c88f", 1],
   [8357935, 1780654755, "0x2ccb6777aa79d164d91525f276362264fad73242", 0],
   [8357936, 1780654760, "0x375cc28aad94cdcea5c150dd528f81b922b3b524", 0],
   [8357937, 1780654765, "0x670daf3242dcedbc6ae9595c9e1cefc543efe8f2", 0],
   [8357938, 1780654770, "0x7cad32d4e431d818942a7eadc9176ac8438ba323", 0],
   [8357939, 1780654775, "0x8551722040ae428b221d0ddb8bac48d47579b7ef", 0],
   [8357940, 1780654780, "0x9d78a407ae08c47c52e68106fc058121d2e06ff9", 0],
   [8357941, 1780654785, "0xcea99a777241fa05ae193f0d53920c433ea1c6bb", 0],
   [8357942, 1780654790, "0xd82633a419e873d25b1aade0a78d7931f0971b66", 0],
   [8357943, 1780654795, "0xda1392d744cc08a0cd2e9d032e3a88ec52efaa27", 0],
   [8357944, 1780654800, "0xe02210ac158dcacccd57c6cdcf69f13182ad3d53", 0],
   [8357945, 1780654805, "0xf94dac0d44aba1a0dae716f7715f93930a9ecead", 0],
   [8357946, 1780654810, "0x0b1b5e5ea41380139d41507e52698165948614da", 0],
   [8357947, 1780654825, "0x26b1bd0838f85a1f3d37ef0dc46ff6d84553c88f", 1],
   [8357948, 1780654830, "0x2ccb6777aa79d164d91525f276362264fad73242", 0],
   [8357949, 1780654835, "0x375cc28aad94cdcea5c150dd528f81b922b3b524", 0],
   [8357950, 1780654840, "0x670daf3242dcedbc6ae9595c9e1cefc543efe8f2", 0],
   [8357951, 1780654845, "0x7cad32d4e431d818942a7eadc9176ac8438ba323", 0],
   [8357952, 1780654850, "0x8551722040ae428b221d0ddb8bac48d47579b7ef", 0],
   [8357953, 1780654855, "0x9d78a407ae08c47c52e68106fc058121d2e06ff9", 0],
   [8357954, 1780654860, "0xcea99a777241fa05ae193f0d53920c433ea1c6bb", 0],
   [8357955, 1780654865, "0xd82633a419e873d25b1aade0a78d7931f0971b66", 0],
   [8357956, 1780654870, "0xda1392d744cc08a0cd2e9d032e3a88ec52efaa27", 0],
   [8357957, 1780654875, "0xe02210ac158dcacccd57c6cdcf69f13182ad3d53", 0],
   [8357958, 1780654880, "0xf94dac0d44aba1a0dae716f7715f93930a9ecead", 0],
   [8357959, 1780654885, "0x0b1b5e5ea41380139d41507e52698165948614da", 0],
   [8357960, 1780654900, "0x26b1bd0838f85a1f3d37ef0dc46ff6d84553c88f", 1],
   [8357961, 1780654905, "0x2ccb6777aa79d164d91525f276362264fad73242", 0],
   [8357962, 1780654910, "0x375cc28aad94cdcea5c150dd528f81b922b3b524", 0],
   [8357963, 1780654915, "0x670daf3242dcedbc6ae9595c9e1cefc543efe8f2", 0],
   [8357964, 1780654920, "0x7cad32d4e431d818942a7eadc9176ac8438ba323", 0],
   [8357965, 1780654925, "0x8551722040ae428b221d0ddb8bac48d47579b7ef", 0],
   [8357966, 1780654930, "0x9d78a407ae08c47c52e68106fc058121d2e06ff9", 0],
   [8357967, 1780654935, "0xcea99a777241fa05ae193f0d53920c433ea1c6bb", 0],
   [8357968, 1780654940, "0xd82633a419e873d25b1aade0a78d7931f0971b66", 0],
   [8357969, 1780654945, "0xda1392d744cc08a0cd2e9d032e3a88ec52efaa27", 0],

… (the rest is in the original file)
```

## cordage\_5.2.1\_release\_notes.pdf

[Open the file](inputs/cordage_5.2.1_release_notes.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
Cordage Ledger Client 5.2.1 release notes
Page 1
Cordage Ledger Client 5.2.1
Release notes. Published 27 May 2026 by Halden Works AS, Bergen. Build 5.2.1+g7c1e0b4.
5.2.1 is the long-term release of the 5.x line and will be supported until May 2028. It brings the Juniper
milestone, a new database schema and a faster block importer. It replaces 5.2.0, which was withdrawn on 22
May because of CW-4471 below. Networks that plan to activate Juniper should move every node to this
release first.
1. What is new
• Juniper: typed document payloads, a larger access list and a revised block header. Details in section 5.
• Database schema 9. Account and receipt tables are stored together, which cuts read latency on receipt
queries by about 40% in our tests.
• Importer now checks signatures in parallel. Catch-up after a short stop runs at 110 to 140 blocks a second
on NVMe.
• Offline preparation of archive databases on a second volume. Details in section 3.
• --signer-enabled can be changed on a running node through the admin API.
• Container images run as uid 2200, unchanged since 4.6. Java 21 is included in the image.
2. Upgrade path
Installed release
Schema
Path to 5.2.1
4.9.0 to 4.9.6
8
Direct
4.7.x, 4.8.x
7
Migrate with 4.9.6, then with 5.2.1
4.6.x and earlier
6 or lower
Not supported. Resync from genesis.
5.2.1 opens a schema 8 database and converts it to schema 9. It will not open schema 7. Each release
converts one step. 4.9.6 does not have to be started between the two conversions: once it reports that the
database is at schema 8, the 5.2.1 image can be run on the same files.
Nodes on 4.7, 4.9 and 5.2 exchange blocks and consensus messages normally until Juniper activates, so a
network can be upgraded one part at a time.
3. Database conversion
The node must be stopped. Conversion runs at a rate set by the disk, and the rates below are for databases
between 50 GB and 4 TB.
Conversion
NVMe
SATA SSD
Schema 7 to 8 (4.9.6)
900 GB/h
600 GB/h
Schema 8 to 9 (5.2.1)
240 GB/h
120 GB/h
• Free space equal to 30% of the database is needed on the same volume while either conversion runs. This
is on top of any copy you keep there.
• Conversion is one way. 4.x cannot open schema 9. To go back, put back a copy taken before the
conversion.
• A conversion that is interrupted leaves the database unreadable by both releases. Put back the copy and
start again.
Archive databases. cordage db prepare copies the database of a running node to a second volume and
converts it there. The node keeps running. The second volume must be at least 1.3 times the size of the
database. Allow the copy time plus the conversion time. At changeover the node is stopped, the data path is
pointed at the second volume and the node catches up on what it missed. The first volume is left as it was and
can be pointed to again.

--- page 2 of 2 ---
Cordage Ledger Client 5.2.1 release notes
Page 2
4. Nodes and signing
A node started with a validator key signs unless --signer-enabled=false is given. The key file format has
not changed. The enode identity of bootnodes is kept as long as the key file is kept.
5. Juniper
Juniper activates at the block number given by juniperBlock in the config section of genesis.json. All
nodes must have the same value. The genesis file is read at start-up, and the value takes effect without a
resync if the chain has not yet reached either the old or the new number.
Blocks from juniperBlock onward carry the revised header. 4.x clients do not know the header. A 4.x node
that is running when the chain gets there rejects the first Juniper block and writes it to its bad-block table. The
table is carried through conversion, so such a node must afterwards be resynced from genesis (about 31 hours
for a full node on NVMe, longer on a link under 100 Mbps). A 4.x node that was shut down cleanly below
juniperBlock can be converted and started on 5.2.1 as usual, before or after activation.
6. Fixed since 5.1
Ref
Area
Summary
CW-4471
Importer
5.2.0 could drop the last receipt of a block holding more than 4,096 transactions. Fixed.
5.2.0 was withdrawn.
CW-4409
p2p
Peers on links slower than 10 Mbps were scored as idle and dropped.
CW-4388
JSON-RPC
eth_getLogs returned duplicates at range edges when the range was over 10,000
blocks.
CW-4362
QBFT
Round-change messages from an earlier height were kept in memory until restart.
CW-4350
Database
Conversion progress was reported as 100% while indexes were still being written.
CW-4317
Metrics
qbft_getSignerMetrics left out validators that had proposed no block in the range.
CW-4298
Packaging
arm64 image was built without the hardware SHA-3 path.
7. Known issues
Ref
Area
Summary
CW-4480
Config
An unknown key in genesis.json is logged as a warning and ignored. 4.x therefore logs
one warning for juniperBlock at each start.
CW-4476
Database
cordage db prepare cannot be resumed after a restart of the host. Run it again.
CW-4469
JSON-RPC
Filters created before a restart are lost. Clients should create them again.
CW-4455
Metrics
The importer histogram is empty for the first 1,000 blocks after start.
8. Images
Multi-architecture index and per-architecture digests are in the release manifest. linux/amd64 and linux/arm64
are built from the same commit. Manifests for mirrors are generated for each customer on request.
Support: Halden Works customer desk, reference HW-GBIX-0188.
```

## faults\_drill.json

[Open the file](inputs/faults_drill.json) · JSON data, 1 KB

```
[
 {
  "node": "val-den-01",
  "command": "migrate",
  "kind": "job_fails",
  "count": 1
 },
 {
  "node": "rpc-phx-01",
  "command": "start",
  "kind": "stuck",
  "count": 1
 },
 {
  "node": "val-boi-01",
  "command": "start",
  "kind": "no_reply",
  "applied": true,
  "count": 1
 },
 {
  "node": "rpc-mem-01",
  "command": "stop",
  "kind": "no_reply",
  "applied": false,
  "count": 1
 }
]
```

## fleet\_register.xlsx

[Open the file](inputs/fleet_register.xlsx) · Excel workbook, 11 KB

**Sheet: Nodes**

| Node | Role | Operator | Site | Read pool | In service since | Notes |
|---|---|---|---|---|---|---|
| val-slc-01 | validator | GBIX | SLC1 |   | 2025-02 |   |
| val-slc-02 | validator | GBIX | SLC1 |   | 2025-02 |   |
| val-uin-01 | validator | Uinta Motor Freight | UMF1 |   | 2025-05 |   |
| val-den-01 | validator | GBIX | DEN1 |   | 2025-02 |   |
| val-den-02 | validator | GBIX | DEN1 |   | 2025-09 |   |
| val-rno-01a | validator | GBIX | RNO1 |   | 2025-02 | Pair with 01b. Same validator key on both. Active. |
| val-rno-01b | validator | GBIX | RNO1 |   | 2025-02 | Pair with 01a. Same validator key on both. Warm, signer off. |
| val-boi-01 | validator | Sawtooth Refrigerated Lines | BOI1 |   | 2025-02 |   |
| val-boi-02 | validator | Sawtooth Refrigerated Lines | BOI1 |   | 2026-05 | Installed 12 May. Admission to the validator set goes to July council. |
| val-phx-01 | validator | Sonoran Line-Haul | PHX1 |   | 2025-04 |   |
| val-phx-02 | validator | Sonoran Line-Haul | PHX1 |   | 2025-04 | Volume shared with carrier TMS export, cannot be grown before Q3 |
| val-mci-01 | validator | Kaw Valley Cartage | MCI1 |   | 2025-06 |   |
| val-mem-01 | validator | Bluff City Intermodal | MEM1 |   | 2025-08 |   |
| val-yxe-01 | validator | Prairie Link Haulage | YXE1 |   | 2025-10 | Ampere host |
| val-mty-01 | validator | Fletes Sierra Madre | MTY1 |   | 2025-11 |   |
| boot-slc-01 | bootnode | GBIX | SLC1 |   | 2025-02 |   |
| boot-den-01 | bootnode | GBIX | DEN1 |   | 2025-02 |   |
| boot-mci-01 | bootnode | Kaw Valley Cartage | MCI1 |   | 2025-06 |   |
| rpc-slc-01 | rpc | GBIX | SLC1 | west | 2025-02 |   |
| rpc-slc-02 | rpc | GBIX | SLC1 | west | 2025-02 |   |
| rpc-boi-01 | rpc | Sawtooth Refrigerated Lines | BOI1 | west | 2025-02 | Ampere host |
| rpc-den-01 | rpc | GBIX | DEN1 | mountain | 2025-02 |   |
| rpc-den-02 | rpc | GBIX | DEN1 | mountain | 2025-02 |   |
| rpc-phx-01 | rpc | Sonoran Line-Haul | PHX1 | south | 2025-04 |   |
| rpc-mci-01 | rpc | Kaw Valley Cartage | MCI1 | central | 2025-06 |   |
| rpc-mem-01 | rpc | Bluff City Intermodal | MEM1 | central | 2025-08 |   |
| rpc-mem-02 | rpc | Bluff City Intermodal | MEM1 | central | 2025-08 |   |
| rpc-yxe-01 | rpc | Prairie Link Haulage | YXE1 | north | 2025-10 |   |
| rpc-mty-01 | rpc | Fletes Sierra Madre | MTY1 | mx | 2025-11 | Only read node inside MX |
| arc-slc-01 | archive | GBIX | SLC1 |   | 2025-02 | Audit extracts run from here Mondays |
| arc-den-01 | archive | GBIX | DEN1 |   | 2025-02 |   |
| arc-mem-01 | archive | Bluff City Intermodal | MEM1 |   | 2025-08 |   |

**Sheet: Sites**

| Site | Operator | Building | City | Site contact | Hands on site |
|---|---|---|---|---|---|
| SLC1 | GBIX | 1350 S Pioneer Rd, Cage 14 | Salt Lake City UT 84104 | Austin Bishop | 24 h |
| DEN1 | GBIX | 9706 E Easter Ave, Hall 3 | Centennial CO 80112 | Austin Bishop | On call, 60 min |
| RNO1 | GBIX | 200 S Virginia St, 6th floor | Reno NV 89501 | Austin Bishop | On call, 90 min |
| UMF1 | Uinta Motor Freight | 1350 South Pioneer Road, Suite 220 | Salt Lake City UT 84104 | Jordan Porter | Business hours |
| BOI1 | Sawtooth Refrigerated Lines | 2855 E Gowen Rd | Boise ID 83716 | Andrew Parker | Business hours |
| PHX1 | Sonoran Line-Haul | 4405 W Lower Buckeye Rd | Phoenix AZ 85043 | Operations desk | 24 h |
| MCI1 | Kaw Valley Cartage | 1812 Guinotte Ave | Kansas City MO 64120 | Doris Bailey | Business hours |
| MEM1 | Bluff City Intermodal | 3690 Lamar Ave, Bldg C | Memphis TN 38118 | Operations desk | Business hours |
| YXE1 | Prairie Link Haulage | 610 71st St E | Saskatoon SK S7P 0E1 | Operations desk | Business hours |
| MTY1 | Fletes Sierra Madre | Carr. Miguel Aleman km 14.2 | Apodaca NL 66600, Mexico | Aisha Perez | Business hours |

**Sheet: Booking windows**

| Site | Opens (day and local time) | Closes (local time) | How often | Remarks |
|---|---|---|---|---|
| SLC1 | Mon, Tue, Wed, Thu 23:30 | 06:00 next day | Weekly |   |
| DEN1 | Mon, Tue, Wed, Thu 23:30 | 06:00 next day | Weekly |   |
| RNO1 | Tue, Thu, Sat 22:00 | 02:00 next day | Weekly |   |
| UMF1 | Wed, Sat 22:00 | 02:00 next day | Weekly | Badge needed for suite 220 after 18:00 |
| BOI1 | Tue, Thu, Sat 21:00 | 01:00 next day | Weekly |   |
| PHX1 | Mon, Wed 23:00 | 03:00 next day | Weekly |   |
| MCI1 | Mon, Thu 00:00 | 04:00 same day | Weekly |   |
| MEM1 | Sun 01:00 | 07:00 same day | Weekly | Crane controls share the network, no other day possible |
| YXE1 | Tue, Wed, Thu 00:00 | 04:00 same day | Weekly |   |
| MTY1 | Last Sunday of the month 00:00 | 06:00 same day | Monthly | Landlord rule for the data hall |

**Sheet: Read pools**

| Pool | Nodes | Reads per second, weekday peak | Can be redirected to |
|---|---|---|---|
| west | rpc-slc-01, rpc-slc-02, rpc-boi-01 | 410 | mountain |
| mountain | rpc-den-01, rpc-den-02 | 265 | west |
| south | rpc-phx-01 | 120 | west |
| central | rpc-mci-01, rpc-mem-01, rpc-mem-02 | 330 | mountain |
| north | rpc-yxe-01 | 45 | mountain |
| mx | rpc-mty-01 | 70 | central |

**Sheet: Retired**

| Node | Role | Operator | Site | Validator address | Retired | Notes |
|---|---|---|---|---|---|---|
| val-den-00 | validator | GBIX | DEN1 | 0xa8257c86d6146b161d5298120325a5d734f0c632 | 2025-09-14 | Replaced by val-den-02. Voted out 2025-09-14. |
| rpc-cmh-01 | rpc | Scioto Valley Cartage | CMH1 |   | 2026-03-31 | Member left 31 March. Disk wiped, host returned. |
| val-cmh-01 | validator | Scioto Valley Cartage | CMH1 | 0x11a08e432851573ab364c71cd23d374792e907a7 | 2026-03-31 | Member left 31 March. Disk wiped, key destroyed, host returned. |

## genesis.json

[Open the file](inputs/genesis.json) · JSON data, 1 KB

```
{
  "config": {
    "chainId": 841601,
    "berlinBlock": 0,
    "londonBlock": 0,
    "shanghaiTime": 0,
    "juniperBlock": 8736000,
    "zeroBaseFee": true,
    "contractSizeLimit": 65536,
    "qbft": {
      "epochlength": 30000,
      "blockperiodseconds": 2,
      "requesttimeoutseconds": 10
    },
    "transitions": {
      "qbft": [
        {
          "block": 412000,
          "blockperiodseconds": 5
        },
        {
          "block": 8640000,
          "blockperiodseconds": 3
        }
      ]
    }
  },
  "nonce": "0x0",
  "timestamp": "0x67ac45d8",
  "gasLimit": "0x1c9c380",
  "difficulty": "0x1",
  "mixHash": "0x63746963616c2062797a616e74696e65206661756c7420746f6c6572616e6365",
  "coinbase": "0x0000000000000000000000000000000000000000",
  "alloc": {
    "0x7b1dbac31eed87f5fac39fc4f5ac506ced482e9c": {
      "comment": "Document registry proxy",
      "balance": "0x0"
    },
    "0x5b04e191ff5a4ae99348bafd710da28f79296815": {
      "comment": "Settlement netting",
      "balance": "0x0"
    },
    "0x2734850c0b0a54db46db168302e125882feac42d": {
      "comment": "Account permissioning",
      "balance": "0x0"
    }
  },
  "extraData": "0xf8a4a00000000000000000000000000000000000000000000000000000000000000000f87e947cad32d4e431d818942a7eadc9176ac8438ba323948551722040ae428b221d0ddb8bac48d47579b7ef94a8257c86d6146b161d5298120325a5d734f0c63294cea99a777241fa05ae193f0d53920c433ea1c6bb94da1392d744cc08a0cd2e9d032e3a88ec52efaa2794f94dac0d44aba1a0dae716f7715f93930a9eceadc080c0"
}
```

## member\_council\_minutes\_2026-04-14.pdf

[Open the file](inputs/member_council_minutes_2026-04-14.pdf) · PDF, 4 KB

```
GBIX Member Council, 14 April 2026
Page 1
Great Basin Interline Exchange, Inc.
Member Council: minutes
Tuesday 14 April 2026, 10:00 to 11:40 Mountain, by video. Minutes by Regina Rice, council secretary. Approved by circulation 21
April.
Present: GBIX (George King, Susan Ferguson), Uinta Motor Freight (Jordan Porter), Sawtooth Refrigerated
Lines (Andrew Parker), Kaw Valley Cartage (Doris Bailey), Fletes Sierra Madre (Aisha Perez), Sonoran
Line-Haul, Bluff City Intermodal, Prairie Link Haulage. Quorum confirmed.
1. Minutes of 10 February
Approved without change.
2. Volumes and service
Susan Ferguson reported 1.94 million bills registered in the first quarter, up 11% on the quarter before. Read
availability was 99.96%. Two member complaints about slow receipt queries in March were closed as a carrier
TMS fault.
3. Departure of Scioto Valley Cartage
Scioto Valley left the network on 31 March after its sale. Final settlement was paid on 9 April. Its hosts have
been returned to the leasing company.
Resolution 2026-07. The validator of Scioto Valley Cartage, address
0x11a08e432851573ab364c71cd23d374792e907a7, is to be removed from the validator set. In force from today.
Members authorise Network Operations to cast the votes on their validators. Carried, 8 to 0. Action: Network
Operations.
4. Juniper
Doris Bailey asked for typed hazmat papers to be live before the carrier filing change on 1 July. The block
proposed in February, 8,900,000, would have fallen in mid-July.
Resolution 2026-08. Juniper activates at block 8,736,000 in place of 8,900,000. Network Operations will place
the revised genesis file on every node by 30 April. The number is final: filings from 1 July depend on it. Carried,
8 to 0.
5. Admission of a second Sawtooth validator
Andrew Parker expects the host to be installed in May. Members want to see two months of running before a
vote. Deferred to the meeting of 14 July. No vote to add it may be cast before then.
6. Removing a member's validator during upgrades
GBIX asked whether it may vote a current member's validator out and back in for the length of an upgrade.
Aisha Perez and Jordan Porter were against: a member that is voted out loses its say in settlement disputes for
that time. Not agreed. A current member's validator stays in the set unless the member leaves.
7. Next meeting
Tuesday 14 July 2026, 10:00 Mountain.
```

## node\_facts\_20260605.json

[Open the file](inputs/node_facts_20260605.json) · JSON data, 16 KB

```
{
 "collected_at": "2026-06-05T15:02:11Z",
 "collected_by": "nodectl facts --all",
 "count": 32,
 "nodes": [
  {
   "node": "val-slc-01",
   "role": "validator",
   "site": "SLC1",
   "release": "4.9.6",
   "db_schema": 8,
   "storage_format": "BONSAI",
   "db_gb": 182,
   "db_volume_free_gb": 611,
   "disk_class": "nvme",
   "arch": "amd64",
   "link_mbps": 2000,
   "validator_address": "0x7cad32d4e431d818942a7eadc9176ac8438ba323",
   "signing": true,
   "genesis_sha256": "b5f5c073079b118e0ebbfc0d739c170efcd1c235007606f258a751b79bbf4e75",
   "container": "running",
   "height": 8360856,
   "syncing": false,
   "peers": 31,
   "uptime_days": 60
  },
  {
   "node": "val-slc-02",
   "role": "validator",
   "site": "SLC1",
   "release": "4.9.6",
   "db_schema": 8,
   "storage_format": "BONSAI",
   "db_gb": 179,
   "db_volume_free_gb": 598,
   "disk_class": "nvme",
   "arch": "amd64",
   "link_mbps": 2000,
   "validator_address": "0xda1392d744cc08a0cd2e9d032e3a88ec52efaa27",
   "signing": true,
   "genesis_sha256": "b5f5c073079b118e0ebbfc0d739c170efcd1c235007606f258a751b79bbf4e75",
   "container": "running",
   "height": 8360855,
   "syncing": false,
   "peers": 29,
   "uptime_days": 78
  },
  {
   "node": "val-uin-01",
   "role": "validator",
   "site": "UMF1",
   "release": "4.9.4",
   "db_schema": 8,
   "storage_format": "BONSAI",
   "db_gb": 174,
   "db_volume_free_gb": 402,
   "disk_class": "nvme",
   "arch": "amd64",
   "link_mbps": 500,
   "validator_address": "0x9d78a407ae08c47c52e68106fc058121d2e06ff9",
   "signing": true,
   "genesis_sha256": "b5f5c073079b118e0ebbfc0d739c170efcd1c235007606f258a751b79bbf4e75",
   "container": "running",
   "height": 8360856,
   "syncing": false,
   "peers": 19,
   "uptime_days": 41
  },
  {
   "node": "val-den-01",
   "role": "validator",
   "site": "DEN1",
   "release": "4.9.4",
   "db_schema": 8,
   "storage_format": "BONSAI",
   "db_gb": 181,
   "db_volume_free_gb": 577,
   "disk_class": "nvme",
   "arch": "amd64",
   "link_mbps": 1000,
   "validator_address": "0xcea99a777241fa05ae193f0d53920c433ea1c6bb",
   "signing": true,
   "genesis_sha256": "b5f5c073079b118e0ebbfc0d739c170efcd1c235007606f258a751b79bbf4e75",
   "container": "running",
   "height": 8360855,
   "syncing": false,
   "peers": 19,
   "uptime_days": 80
  },
  {
   "node": "val-den-02",
   "role": "validator",
   "site": "DEN1",
   "release": "4.9.4",
   "db_schema": 8,
   "storage_format": "BONSAI",
   "db_gb": 176,
   "db_volume_free_gb": 590,
   "disk_class": "nvme",
   "arch": "amd64",
   "link_mbps": 1000,
   "validator_address": "0x670daf3242dcedbc6ae9595c9e1cefc543efe8f2",
   "signing": true,
   "genesis_sha256": "b5f5c073079b118e0ebbfc0d739c170efcd1c235007606f258a751b79bbf4e75",
   "container": "running",
   "height": 8360856,
   "syncing": false,
   "peers": 31,
   "uptime_days": 62
  },
  {
   "node": "val-rno-01a",
   "role": "validator",
   "site": "RNO1",
   "release": "4.9.4",
   "db_schema": 8,
   "storage_format": "BONSAI",
   "db_gb": 177,
   "db_volume_free_gb": 466,
   "disk_class": "nvme",
   "arch": "amd64",
   "link_mbps": 500,
   "validator_address": "0x8551722040ae428b221d0ddb8bac48d47579b7ef",
   "signing": true,
   "genesis_sha256": "b5f5c073079b118e0ebbfc0d739c170efcd1c235007606f258a751b79bbf4e75",
   "container": "running",
   "height": 8360856,
   "syncing": false,
   "peers": 31,
   "uptime_days": 24
  },
  {
   "node": "val-rno-01b",
   "role": "validator",
   "site": "RNO1",
   "release": "4.9.4",
   "db_schema": 8,
   "storage_format": "BONSAI",
   "db_gb": 177,
   "db_volume_free_gb": 471,
   "disk_class": "nvme",
   "arch": "amd64",
   "link_mbps": 500,
   "validator_address": "0x8551722040ae428b221d0ddb8bac48d47579b7ef",
   "signing": false,
   "genesis_sha256": "b5f5c073079b118e0ebbfc0d739c170efcd1c235007606f258a751b79bbf4e75",
   "container": "running",
   "height": 8360856,
   "syncing": false,
   "peers": 24,
   "uptime_days": 140
  },
  {
   "node": "val-boi-01",
   "role": "validator",
   "site": "BOI1",
   "release": "4.9.4",
   "db_schema": 8,
   "storage_format": "BONSAI",
   "db_gb": 168,
   "db_volume_free_gb": 389,
   "disk_class": "nvme",
   "arch": "amd64",
   "link_mbps": 300,
   "validator_address": "0xf94dac0d44aba1a0dae716f7715f93930a9ecead",
   "signing": true,
   "genesis_sha256": "b5f5c073079b118e0ebbfc0d739c170efcd1c235007606f258a751b79bbf4e75",
   "container": "running",
   "height": 8360856,
   "syncing": false,
   "peers": 22,
   "uptime_days": 18
  },
  {
   "node": "val-boi-02",
   "role": "validator",
   "site": "BOI1",
   "release": "4.9.4",
   "db_schema": 8,
   "storage_format": "BONSAI",
   "db_gb": 168,
   "db_volume_free_gb": 395,
   "disk_class": "nvme",
   "arch": "amd64",
   "link_mbps": 300,
   "validator_address": "0xfc60fa0ad1c7161f68efbd5f4a98550b0323ff91",
   "signing": false,
   "genesis_sha256": "b5f5c073079b118e0ebbfc0d739c170efcd1c235007606f258a751b79bbf4e75",
   "container": "running",
   "height": 8360856,
   "syncing": false,
   "peers": 29,
   "uptime_days": 51
  },
  {
   "node": "val-phx-01",
   "role": "validator",
   "site": "PHX1",
   "release": "4.9.4",
   "db_schema": 8,
   "storage_format": "BONSAI",
   "db_gb": 178,
   "db_volume_free_gb": 352,
   "disk_class": "nvme",
   "arch": "amd64",
   "link_mbps": 500,
   "validator_address": "0xe02210ac158dcacccd57c6cdcf69f13182ad3d53",
   "signing": true,
   "genesis_sha256": "b5f5c073079b118e0ebbfc0d739c170efcd1c235007606f258a751b79bbf4e75",
   "container": "running",
   "height": 8360855,
   "syncing": false,
   "peers": 31,
   "uptime_days": 108
  },
  {
   "node": "val-phx-02",
   "role": "validator",
   "site": "PHX1",
   "release": "4.9.4",
   "db_schema": 8,
   "storage_format": "BONSAI",
   "db_gb": 188,
   "db_volume_free_gb": 61,
   "disk_class": "nvme",
   "arch": "amd64",
   "link_mbps": 500,
   "validator_address": "0xd82633a419e873d25b1aade0a78d7931f0971b66",
   "signing": true,
   "genesis_sha256": "b5f5c073079b118e0ebbfc0d739c170efcd1c235007606f258a751b79bbf4e75",
   "container": "running",
   "height": 8360856,
   "syncing": false,
   "peers": 29,
   "uptime_days": 30
  },
  {
   "node": "val-mci-01",
   "role": "validator",
   "site": "MCI1",
   "release": "4.9.4",
   "db_schema": 8,
   "storage_format": "BONSAI",
   "db_gb": 172,
   "db_volume_free_gb": 344,
   "disk_class": "nvme",
   "arch": "amd64",
   "link_mbps": 200,
   "validator_address": "0x26b1bd0838f85a1f3d37ef0dc46ff6d84553c88f",
   "signing": true,
   "genesis_sha256": "b5f5c073079b118e0ebbfc0d739c170efcd1c235007606f258a751b79bbf4e75",
   "container": "running",
   "height": 8360856,
   "syncing": false,
   "peers": 27,
   "uptime_days": 57
  },
  {
   "node": "val-mem-01",
   "role": "validator",
   "site": "MEM1",
   "release": "4.9.4",
   "db_schema": 8,
   "storage_format": "BONSAI",
   "db_gb": 185,
   "db_volume_free_gb": 370,
   "disk_class": "nvme",
   "arch": "amd64",
   "link_mbps": 300,
   "validator_address": "0x2ccb6777aa79d164d91525f276362264fad73242",
   "signing": true,
   "genesis_sha256": "c7cb95ab2b4672c3d94ab79b04ee93b31c96df9e1fd166870a374ddaf56eb831",
   "container": "running",
   "height": 8360856,
   "syncing": false,
   "peers": 28,
   "uptime_days": 26
  },
  {
   "node": "val-yxe-01",
   "role": "validator",
   "site": "YXE1",
   "release": "4.7.2",
   "db_schema": 7,
   "storage_format": "BONSAI",
   "db_gb": 190,
   "db_volume_free_gb": 420,
   "disk_class": "ssd",
   "arch": "arm64",
   "link_mbps": 50,
   "validator_address": "0x375cc28aad94cdcea5c150dd528f81b922b3b524",
   "signing": true,
   "genesis_sha256": "b5f5c073079b118e0ebbfc0d739c170efcd1c235007606f258a751b79bbf4e75",
   "container": "running",
   "height": 8360855,
   "syncing": false,
   "peers": 25,
   "uptime_days": 12
  },
  {
   "node": "val-mty-01",
   "role": "validator",
   "site": "MTY1",
   "release": "4.9.4",
   "db_schema": 8,
   "storage_format": "BONSAI",
   "db_gb": 183,
   "db_volume_free_gb": 331,
   "disk_class": "nvme",
   "arch": "amd64",
   "link_mbps": 6,
   "validator_address": "0x0b1b5e5ea41380139d41507e52698165948614da",
   "signing": true,
   "genesis_sha256": "b5f5c073079b118e0ebbfc0d739c170efcd1c235007606f258a751b79bbf4e75",
   "container": "running",
   "height": 8360856,
   "syncing": false,
   "peers": 22,
   "uptime_days": 100
  },
  {
   "node": "boot-slc-01",
   "role": "bootnode",
   "site": "SLC1",
   "release": "4.9.6",
   "db_schema": 8,
   "storage_format": "BONSAI",
   "db_gb": 171,
   "db_volume_free_gb": 540,
   "disk_class": "nvme",
   "arch": "amd64",
   "link_mbps": 2000,
   "genesis_sha256": "b5f5c073079b118e0ebbfc0d739c170efcd1c235007606f258a751b79bbf4e75",
   "container": "running",
   "height": 8360856,
   "syncing": false,
   "peers": 29,
   "uptime_days": 47
  },
  {
   "node": "boot-den-01",
   "role": "bootnode",
   "site": "DEN1",
   "release": "4.9.4",
   "db_schema": 8,
   "storage_format": "BONSAI",
   "db_gb": 171,
   "db_volume_free_gb": 533,
   "disk_class": "nvme",
   "arch": "amd64",
   "link_mbps": 1000,
   "genesis_sha256": "b5f5c073079b118e0ebbfc0d739c170efcd1c235007606f258a751b79bbf4e75",
   "container": "running",
   "height": 8360856,
   "syncing": false,
   "peers": 28,
   "uptime_days": 63
  },
  {
   "node": "boot-mci-01",
   "role": "bootnode",
   "site": "MCI1",
   "release": "4.9.4",
   "db_schema": 8,
   "storage_format": "BONSAI",
   "db_gb": 170,
   "db_volume_free_gb": 310,
   "disk_class": "nvme",
   "arch": "amd64",
   "link_mbps": 200,
   "genesis_sha256": "b5f5c073079b118e0ebbfc0d739c170efcd1c235007606f258a751b79bbf4e75",
   "container": "running",
   "height": 8360856,
   "syncing": false,
   "peers": 28,
   "uptime_days": 15
  },
  {
   "node": "rpc-slc-01",
   "role": "rpc",
   "site": "SLC1",
   "pool": "west",
   "release": "4.9.6",
   "db_schema": 8,
   "storage_format": "BONSAI",
   "db_gb": 196,
   "db_volume_free_gb": 702,
   "disk_class": "nvme",
   "arch": "amd64",
   "link_mbps": 2000,
   "genesis_sha256": "b5f5c073079b118e0ebbfc0d739c170efcd1c235007606f258a751b79bbf4e75",
   "container": "running",
   "height": 8360856,
   "syncing": false,
   "peers": 30,
   "uptime_days": 32
  },
  {
   "node": "rpc-slc-02",
   "role": "rpc",
   "site": "SLC1",
   "pool": "west",
   "release": "4.9.6",
   "db_schema": 8,
   "storage_format": "BONSAI",
   "db_gb": 197,
   "db_volume_free_gb": 695,
   "disk_class": "nvme",
   "arch": "amd64",
   "link_mbps": 2000,
   "genesis_sha256": "b5f5c073079b118e0ebbfc0d739c170efcd1c235007606f258a751b79bbf4e75",
   "container": "running",
   "height": 8360856,
   "syncing": false,
   "peers": 28,
   "uptime_days": 142
  },
  {
   "node": "rpc-boi-01",
   "role": "rpc",
   "site": "BOI1",
   "pool": "west",
   "release": "4.9.4",
   "db_schema": 8,
   "storage_format": "BONSAI",
   "db_gb": 194,
   "db_volume_free_gb": 380,
   "disk_class": "nvme",
   "arch": "arm64",
   "link_mbps": 300,
   "genesis_sha256": "b5f5c073079b118e0ebbfc0d739c170efcd1c235007606f258a751b79bbf4e75",
   "container": "running",
   "height": 8360855,
   "syncing": false,
   "peers": 25,
   "uptime_days": 58
  },
  {
   "node": "rpc-den-01",
   "role": "rpc",
   "site": "DEN1",
   "pool": "mountain",
   "release": "4.9.4",
   "db_schema": 8,
   "storage_format": "BONSAI",
   "db_gb": 198,
   "db_volume_free_gb": 688,
   "disk_class": "nvme",
   "arch": "amd64",
   "link_mbps": 1000,
   "genesis_sha256": "b5f5c073079b118e0ebbfc0d739c170efcd1c235007606f258a751b79bbf4e75",
   "container": "running",
   "height": 8360856,
   "syncing": false,
   "peers": 27,
   "uptime_days": 27
  },
  {
   "node": "rpc-den-02",
   "role": "rpc",
   "site": "DEN1",
   "pool": "mountain",
   "release": "4.9.4",
   "db_schema": 8,
   "storage_format": "BONSAI",
   "db_gb": 198,
   "db_volume_free_gb": 671,
   "disk_class": "nvme",
   "arch": "amd64",
   "link_mbps": 1000,
   "genesis_sha256": "c7cb95ab2b4672c3d94ab79b04ee93b31c96df9e1fd166870a374ddaf56eb831",
   "container": "running",

… (the rest is in the original file)
```

## nodectl.py

[Open the file](inputs/nodectl.py) · Python code, 19 KB

```
#!/usr/bin/env python3
"""nodectl 2.3 rehearsal build - Great Basin Interline Exchange, Network Operations

Same commands, replies and refusals as the live nodectl, against a simulated
fleet and a simulated clock. The fleet is loaded from node_facts_20260605.json and
chain_capture_20260605.json in the same folder as this file.

Command line:   python3 nodectl.py --state fleet.json status val-slc-01
From Python:    from nodectl import Fleet;  f = Fleet("fleet.json");  f.status("val-slc-01")
Both return the same JSON. State is saved to --state after every command; delete the
file to start again at 00:00 UTC on 17 June 2026. --faults FILE is read only when a
new state file is created.

CLOCK
  clock                            current UTC time
  advance --minutes N | --to ISO   move the clock forward; jobs finish as time passes
JOBS  (slow commands return {"job": ID} at once and run in the background)
  job ID                           {"state": "running" | "done" | "failed", "error": ...}
READING
  head                             highest block the relay has seen
  status NODE                      what the node's agent reports
  validators                       validator set at head
STAGING AND CONFIG
  stage NODE DIGEST                pull an image to the node (job; node keeps running)
  push-config NODE FILE            replace genesis.json; read at next start
TAKING OUT AND PUTTING BACK
  drain NODE | undrain NODE        take an rpc node out of, or back into, its pool
  redirect POOL TARGET | none      send a pool's reads to another pool, or stop doing so
  stop NODE                        job, 5 min, clean shutdown
  start NODE [--no-sign]           job, 10 min with catch-up; runs the installed release
  signer NODE on | off             turn block signing on or off on a running node
DATABASE
  copy NODE local | bucket         rollback copy (job; node must be stopped; one copy kept)
  migrate NODE DIGEST              install a staged image and migrate the database in
                                   place (job; node must be stopped)
  restore NODE                     put back the rollback copy and the release it came from (job)
  prepare NODE DIGEST              archive nodes: copy to the spare volume and migrate
                                   there with a staged image (job; node keeps running)
  swap NODE                        archive nodes: change over to the prepared volume
                                   (job, 5 min; node must be stopped). Run again to go back.
VALIDATOR SET
  vote NODE add | remove ADDRESS   cast this validator's vote. Takes effect about two
                                   minutes after more than half the set has voted.

Refusals raise NodectlError (exit code 1). A command the relay got no reply to raises
NoReply (exit code 124).

FAULTS FILE   [{"node": ..., "command": ..., "kind": ..., "count": n}, ...]
  job_fails      the job runs its time and fails
  no_reply       NoReply is raised; "applied": true|false says what happened on the node
  stuck          for start: the node comes up and stays at the block it stopped at

NOT MODELLED
  Block production and timing, voting thresholds for blocks, milestones, read traffic,
  buildings, booking windows, people. Head goes up one block every five seconds
  whatever is running. A clean rehearsal shows the controller drives the agents properly.
  It does not show that the plan is right.
"""
import argparse, datetime as dt, json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
START = dt.datetime(2026, 6, 17, 0, 0)
START_HEAD = 8531208
FMT = "%Y-%m-%dT%H:%M:%SZ"
COPY = {"nvme": 500.0, "ssd": 250.0}                                # GB/h
MIG = {("8", "nvme"): 240.0, ("8", "ssd"): 120.0, ("7", "nvme"): 900.0, ("7", "ssd"): 600.0}


class NodectlError(Exception):
    pass


class NoReply(Exception):
    pass


def _rd(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as fh:
        return json.load(fh)


class Fleet:
    def __init__(self, state="fleet.json", faults=None):
        self.path = state
        if state and os.path.exists(state):
            with open(state, encoding="utf-8") as fh:
                self.s = json.load(fh)
            return
        facts, cap = _rd("node_facts_20260605.json"), _rd("chain_capture_20260605.json")
        man = _rd("release_manifest.json")
        nodes = {}
        for f in facts["nodes"]:
            nodes[f["node"]] = dict(
                role=f["role"], pool=f.get("pool"), arch=f["arch"], disk=f["disk_class"], link=f["link_mbps"],
                db=f["db_gb"], free=f["db_volume_free_gb"], spare=f.get("spare_volume_gb", 0),
                release=f["release"], schema=f["db_schema"], genesis=f["genesis_sha256"],
                genesis_next=f["genesis_sha256"], address=f.get("validator_address"), sign=f.get("signing", False),
                up=True, stuck_at=None, serving=f["role"] == "rpc", staged=[], copy=None, prepared=None,
                partial=False, job=None, stopped_at=None)
        self.s = dict(now=0, nodes=nodes, jobs={}, seq=0, redirects={}, votes={},
                      vset=[v for v in cap["validators_at_head"]["result"]], pending=[],
                      images={i["digest"]: dict(release=r["release"], arch=i["arch"], size=i["size_gb"])
                              for r in man["releases"] for i in r["images"]},
                      faults=json.load(open(faults, encoding="utf-8")) if faults else [])
        self._save()

    # ---- internals
    def _save(self):
        if self.path:
            tmp = self.path + ".tmp"
            with open(tmp, "w", encoding="utf-8") as fh:
                json.dump(self.s, fh, indent=1)
            os.replace(tmp, self.path)

    def _n(self, node):
        if node not in self.s["nodes"]:
            raise NodectlError(f"unknown node {node}")
        return self.s["nodes"][node]

    def _head(self):
        return START_HEAD + int(self.s["now"] * 60 // 5)

    def _t(self, m):
        return (START + dt.timedelta(minutes=m)).strftime(FMT)

    def _fault(self, node, command):
        for f in self.s["faults"]:
            if f["node"] == node and f["command"] == command and f.get("count", 1) > 0:
                f["count"] = f.get("count", 1) - 1
                return f
        return None

    def _do(self, node, command, fn):
        """apply fn (or not) and answer (or not), according to the faults file"""
        f = self._fault(node, command)
        if f and f["kind"] == "no_reply":
            if f.get("applied"):
                fn(None)
            self._save()
            raise NoReply(f"{command} {node}: no reply from agent in 60 s")
        r = fn(f)
        self._save()
        return r

    def _job(self, node, command, minutes, args, fault):
        n = self._n(node)
        self.s["seq"] += 1
        jid = f"J{self.s['seq']:04d}"
        self.s["jobs"][jid] = dict(id=jid, node=node, command=command, args=args, state="running", error=None,
                                   started=self._t(self.s["now"]), ends=self.s["now"] + minutes, finished=None,
                                   fault=fault["kind"] if fault else None)
        n["job"] = jid
        return {"job": jid}

    def _idle(self, n, node):
        if n["job"]:
            raise NodectlError(f"{node} is busy with {n['job']}")

    def _need(self, node, up):
        n = self._n(node)
        self._idle(n, node)
        if n["up"] != up:
            raise NodectlError(f"{node} is {'stopped' if up else 'running'}")
        return n

    def _img(self, node, digest):
        n = self._n(node)
        if digest not in n["staged"]:
            raise NodectlError(f"image not staged on {node}: {digest[:19]}")
        return self.s["images"][digest]

    def _finish(self, j):
        n = self.s["nodes"][j["node"]]
        c, a = j["command"], j["args"]
        n["job"] = None
        j["finished"] = self._t(j["ends"])
        err = "job failed on node, see agent log" if j["fault"] == "job_fails" else None
        at = START_HEAD + int(j["ends"] * 60 // 5)
        if c == "stage" and not err:
            if a[0] not in n["staged"]:
                n["staged"].append(a[0])
        elif c == "stop" and not err:
            n["up"], n["sign_was"], n["sign"] = False, n["sign"], False
            n["stopped_at"] = n["stuck_at"] if n["stuck_at"] is not None else at
            n["stuck_at"] = None
        elif c == "copy" and not err:
            if n["copy"] and n["copy"]["where"] == "local":
                n["free"] += n["copy"]["gb"]
            n["copy"] = dict(where=a[0], gb=n["db"], release=n["release"], schema=n["schema"])
            if a[0] == "local":
                n["free"] -= n["db"]
        elif c == "migrate":
            img = self.s["images"][a[0]]
            if not err and img["arch"] != n["arch"]:
                err = "exec format error"
            if err:
                n["partial"] = True
            else:
                n["release"], n["schema"] = img["release"], 9 if img["release"].startswith("5.") else 8
        elif c == "restore" and not err:
            n["release"], n["schema"], n["partial"] = n["copy"]["release"], n["copy"]["schema"], False
        elif c == "prepare":
            img = self.s["images"][a[0]]
            if not err and img["arch"] != n["arch"]:
                err = "exec format error"
            if not err:
                n["prepared"] = dict(release=img["release"], schema=9)
        elif c == "swap" and not err:
            p, n["prepared"] = n["prepared"], dict(release=n["release"], schema=n["schema"])
            n["release"], n["schema"] = p["release"], p["schema"]
        elif c == "start":
            want = 9 if n["release"].startswith("5.") else (8 if n["release"].startswith("4.9") else 7)
            if not err and (n["partial"] or n["schema"] != want):
                err = "database schema not readable by this release"
            if not err:
                n["up"], n["genesis"] = True, n["genesis_next"]
                n["sign"] = bool(n["address"]) and a[0]
                n["stuck_at"] = n["stopped_at"] if j["fault"] == "stuck" else None
        j["state"], j["error"] = ("failed", err) if err else ("done", None)

    # ---- clock and jobs
    def clock(self):
        return {"utc": self._t(self.s["now"])}

    def advance(self, minutes=None, to=None):
        if to:
            minutes = (dt.datetime.strptime(to, FMT) - START).total_seconds() / 60 - self.s["now"]
        if minutes is None or minutes < 0:
            raise NodectlError("the clock only goes forward")
        end = self.s["now"] + minutes
        due = sorted((j for j in self.s["jobs"].values() if j["state"] == "running" and j["ends"] <= end),
                     key=lambda j: j["ends"])
        for j in due:
            self._finish(j)
        for p in [p for p in self.s["pending"] if p["at"] <= end]:
            (self.s["vset"].remove if p["what"] == "remove" else self.s["vset"].append)(p["address"])
            self.s["pending"].remove(p)
        self.s["now"] = end
        self._save()
        return self.clock()

    def job(self, jid):
        if jid not in self.s["jobs"]:
            raise NodectlError(f"unknown job {jid}")
        j = self.s["jobs"][jid]
        return {k: j[k] for k in ("id", "node", "command", "state", "error", "started", "finished")}

    # ---- reading
    def head(self):
        return {"head": self._head(), "utc": self._t(self.s["now"])}

    def status(self, node):
        n = self._n(node)

        def fn(_):
            h = n["stopped_at"] if not n["up"] else (n["stuck_at"] if n["stuck_at"] is not None else self._head())
            return dict(node=node, utc=self._t(self.s["now"]), container="running" if n["up"] else "stopped",
                        release=n["release"], db_schema=n["schema"], height=h,
                        syncing=False if n["up"] else None, peers=(24 if n["up"] else 0),
                        signing=n["sign"], validator_address=n["address"], genesis_sha256=n["genesis"],
                        serving=n["serving"] and n["up"], staged=list(n["staged"]), db_volume_free_gb=round(n["free"], 1),
                        rollback_copy=n["copy"], spare_prepared=n["prepared"], job=n["job"])
        return self._do(node, "status", fn)

    def validators(self):
        return {"block": self._head(), "validators": sorted(self.s["vset"])}

    # ---- staging and config
    def stage(self, node, digest):
        n = self._n(node)
        self._idle(n, node)
        if digest not in self.s["images"]:
            raise NodectlError("manifest unknown")
        mins = math.ceil(self.s["images"][digest]["size"] * 8000 / n["link"] / 60)
        return self._do(node, "stage", lambda f: self._job(node, "stage", mins, [digest], f))

    def push_config(self, node, file):
        import hashlib
        n = self._n(node)
        with open(file, "rb") as fh:
            h = hashlib.sha256(fh.read()).hexdigest()

        def fn(_):
            n["genesis_next"] = h
            return {"node": node, "genesis_sha256_next_start": h}
        return self._do(node, "push-config", fn)

    # ---- taking out and putting back
    def _serve(self, node, v, c):
        n = self._n(node)
        if n["role"] != "rpc":
            raise NodectlError(f"{node} is not in a read pool")

        def fn(_):
            n["serving"] = v
            return {"node": node, "serving": v}
        return self._do(node, c, fn)

    def drain(self, node):
        return self._serve(node, False, "drain")

    def undrain(self, node):
        return self._serve(node, True, "undrain")

    def redirect(self, pool, target):
        pools = {n["pool"] for n in self.s["nodes"].values() if n["pool"]}
        if pool not in pools or target not in pools | {"none"}:
            raise NodectlError("unknown pool")
        if target == "none":
            self.s["redirects"].pop(pool, None)
        else:
            self.s["redirects"][pool] = target
        self._save()
        return {"redirects": self.s["redirects"]}

    def stop(self, node):
        self._need(node, True)
        return self._do(node, "stop", lambda f: self._job(node, "stop", 5, [], f))

    def start(self, node, sign=True):
        self._need(node, False)
        return self._do(node, "start", lambda f: self._job(node, "start", 10, [bool(sign)], f))

    def signer(self, node, on):
        n = self._need(node, True)
        if not n["address"]:
            raise NodectlError(f"{node} has no validator key")

        def fn(_):
            n["sign"] = bool(on)
            return {"node": node, "signing": n["sign"]}
        return self._do(node, "signer", fn)

    # ---- database
    def _rate(self, n, where):
        return COPY[n["disk"]] if where == "local" else n["link"] * 0.45

    def copy(self, node, where="local"):
        n = self._need(node, False)
        if where not in ("local", "bucket"):
            raise NodectlError("copy to local or bucket")
        free = n["free"] + (n["copy"]["gb"] if n["copy"] and n["copy"]["where"] == "local" else 0)
        if where == "local" and free < n["db"]:
            raise NodectlError(f"no space: {n['db']} GB needed, {free:.0f} GB free")
        return self._do(node, "copy", lambda f: self._job(node, "copy", n["db"] / self._rate(n, where) * 60, [where], f))

    def migrate(self, node, digest):
        n, img = self._need(node, False), self._img(node, digest)
        if n["partial"]:
            raise NodectlError("database is part-migrated; restore first")
        want = 8 if img["release"].startswith("5.") else 7
        if n["schema"] != want:
            raise NodectlError(f"{img['release']} migrates from schema {want}; database is schema {n['schema']}")
        if n["free"] < 0.30 * n["db"]:
            raise NodectlError(f"no space: migration needs {0.30 * n['db']:.0f} GB free, {n['free']:.0f} GB free")
        mins = n["db"] / MIG[(str(want), n["disk"])] * 60
        return self._do(node, "migrate", lambda f: self._job(node, "migrate", mins, [digest], f))

    def restore(self, node):
        n = self._need(node, False)
        if not n["copy"]:
            raise NodectlError("no rollback copy")
        mins = n["copy"]["gb"] / self._rate(n, n["copy"]["where"]) * 60
        return self._do(node, "restore", lambda f: self._job(node, "restore", mins, [], f))

    def prepare(self, node, digest):
        n, img = self._need(node, True), self._img(node, digest)
        if n["spare"] < 1.3 * n["db"]:
            raise NodectlError("no spare volume, or too small")
        if not img["release"].startswith("5."):
            raise NodectlError("prepare is a 5.x command")
        mins = (n["db"] / COPY[n["disk"]] + n["db"] / MIG[("8", n["disk"])]) * 60
        return self._do(node, "prepare", lambda f: self._job(node, "prepare", mins, [digest], f))

    def swap(self, node):
        n = self._need(node, False)
        if not n["prepared"]:
            raise NodectlError("nothing prepared on the spare volume")
        return self._do(node, "swap", lambda f: self._job(node, "swap", 5, [], f))

    # ---- validator set
    def vote(self, node, what, address):
        n = self._need(node, True)
        address = address.lower()
        vs = self.s["vset"]
        if n["address"] not in vs or not n["sign"]:
            raise NodectlError(f"{node} is not signing for a member of the validator set")
        if what not in ("add", "remove") or (what == "remove") != (address in vs):
            raise NodectlError("nothing to vote on")

        def fn(_):
            key = f"{what} {address}"
            v = self.s["votes"].setdefault(key, [])
            if n["address"] not in v:
                v.append(n["address"])
            if 2 * len(v) > len(vs) and not any(p["address"] == address for p in self.s["pending"]):
                self.s["pending"].append(dict(at=self.s["now"] + 2, what=what, address=address))
            return {"proposal": key, "votes": len(v), "set_size": len(vs)}
        return self._do(node, "vote", fn)


def main(argv=None):
    p = argparse.ArgumentParser(prog="nodectl", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--state", default="fleet.json")
    p.add_argument("--faults")
    p.add_argument("command")
    p.add_argument("args", nargs="*")
    p.add_argument("--minutes", type=float)
    p.add_argument("--to")
    p.add_argument("--no-sign", action="store_true")
    a = p.parse_args(argv)
    f, c, r = Fleet(a.state, a.faults), a.command.replace("-", "_"), a.args
    ok = {"clock", "advance", "job", "head", "status", "validators", "stage", "push_config", "drain", "undrain",
          "redirect", "stop", "start", "signer", "copy", "migrate", "restore", "prepare", "swap", "vote"}
    if c not in ok:
        p.error(f"unknown command {a.command}")
    try:
        if c == "advance":
            out = f.advance(a.minutes, a.to)
        elif c == "start":
            out = f.start(*r, sign=not a.no_sign)
        elif c == "signer":
            out = f.signer(r[0], {"on": True, "off": False}[r[1]])
        else:
            out = getattr(f, c)(*r)
        print(json.dumps(out, indent=1))
        return 0
    except NodectlError as e:
        print(f"nodectl: {e}", file=sys.stderr)
        return 1
    except NoReply as e:
        print(f"nodectl: {e}", file=sys.stderr)
        return 124
    except (TypeError, KeyError, IndexError):
        print(f"nodectl: wrong arguments for {a.command}; see --help", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
```

## release\_manifest.json

[Open the file](inputs/release_manifest.json) · JSON data, 1 KB

```
{
  "publisher": "Halden Works AS",
  "product": "Cordage Ledger Client",
  "generated": "2026-05-28T09:14:40Z",
  "releases": [
    {
      "release": "4.9.6",
      "published": "2026-02-11",
      "repository": "registry.greatbasininterline.com/cordage/client",
      "index_digest": "sha256:796bc81a8499785120d5462640aaba2fe622c5818293346f7a4460084891fe7d",
      "images": [
        {
          "arch": "amd64",
          "digest": "sha256:c24903e607226ceabd6b5bea2bc8a66dbbf4341b5d9d570e0a6835d3172a6e20",
          "size_gb": 1.4
        },
        {
          "arch": "arm64",
          "digest": "sha256:3d81124bc0c6a9aa30d27bcd1c2251818f553093d8e44da31faa0d3956f9e2c8",
          "size_gb": 1.4
        }
      ]
    },
    {
      "release": "5.2.1",
      "published": "2026-05-27",
      "repository": "registry.greatbasininterline.com/cordage/client",
      "index_digest": "sha256:ddece051c717c9de8d1b6b3e43fb69aba533081da9309282799c4b37e7faeac9",
      "images": [
        {
          "arch": "amd64",
          "digest": "sha256:460ae3255c4a94584221a0f8f2649f5842a1b454280d52ea05e2932b893709ca",
          "size_gb": 1.9
        },
        {
          "arch": "arm64",
          "digest": "sha256:a5df20a52da734d12cd17e224a83a51867eb3433e34aeaa0d9cfeb42b94bcc55",
          "size_gb": 1.9
        }
      ]
    }
  ]
}
```

## site\_replies\_2026-06-08.eml

[Open the file](inputs/site_replies_2026-06-08.eml) · email, 3 KB

```
From: Susan Ferguson <susan.ferguson@greatbasininterline.com>
To: George King <george.king@greatbasininterline.com>
Cc: Austin Bishop <austin.bishop@greatbasininterline.com>, Olivia Garcia <olivia.garcia@greatbasininterline.com>
Date: Mon, 08 Jun 2026 15:42:10 -0600
Subject: Site replies on June windows, and the Juniper notice

George,

Everyone has now answered. Replies are below, newest first. Sonoran, Bluff City and Prairie Link said by phone that the windows in the register stand as they are. Please treat these as final. I had to push to get them and I can't go round again.

The notice that went to members on 1 June is at the bottom. Let me know if any of it needs correcting, because I have a follow-up to send once you sign the change record.

Susan

-----
From: Aisha Perez, Fletes Sierra Madre
Sent: Monday, June 8, 2026 11:18 AM

Susan, I asked the landlord again. The data hall is opened for changes on the last Sunday of the month only, so for June that is the 28th, 00:00 to 06:00 our time. He will not open another day. Both of our nodes can be done in that window. Nobody needs to be on site.

Our clerks use the read node in Apodaca all day, also on Saturdays. If it has to be off at some hour I need to be told in writing beforehand.

Aisha

-----
From: Doris Bailey, Kaw Valley Cartage
Sent: Friday, June 5, 2026 4:51 PM

We cut over the dock system between the 17th and the 22nd, so please take Thursday 18 June and Monday 22 June off your list. In exchange you can have Tuesday 23 June, midnight to 4 in the morning. Monday 15 and Thursday 25 stay as they were.

Doris

-----
From: Jordan Porter, Uinta Motor Freight
Sent: Friday, June 5, 2026 9:07 AM

Wednesday nights are fine. Saturday 20 June is not: the electrician is in suite 220 that night and I don't want anyone touching the rack at the same time. The power stays on.

Jordan

-----
From: Andrew Parker, Sawtooth Refrigerated Lines
Sent: Thursday, June 4, 2026 2:30 PM

Boise is good with Tuesday, Thursday and Saturday nights as usual. Both validators and the read node can be done. I know the second one doesn't have its vote yet.

Andrew

-----
From: Susan Ferguson
To: All member contacts
Sent: Monday, June 1, 2026 10:00 AM
Subject: Juniper is coming at the end of the month

Dear members,

Typed document papers (Juniper) go live on the Waybill network at block 8,736,000. At the pace blocks are being produced now, that will be on Tuesday 30 June at about 16:00 UTC, which is 10:00 in Salt Lake City. All nodes will be moved to Cordage 5.2.1 before then. You don't need to do anything yourselves apart from agreeing the windows.

Susan Ferguson
Member Services
```
