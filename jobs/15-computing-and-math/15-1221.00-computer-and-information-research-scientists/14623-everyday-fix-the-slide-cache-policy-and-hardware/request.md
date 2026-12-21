**Slide cache working thread**
Wednesday, 14 October 2026

**Beverly Kelly** (Director, Research Computing), 9:12 AM
Good morning, Dr. Romero. Digital Pathology has asked for our help with the slow slide opens at sign-out. Infrastructure has proposed larger cache drives for both nodes. Before I sign for hardware, I would like you to establish why the cache is performing poorly and whether a better cache policy would change what we need to buy.

**Miguel Olson** (Manager, Digital Pathology Systems), 9:20 AM
Good morning. I have placed three weeks of request trace, the production policy, our replay script and the service note in the folder. Section 3 of the note lists the four targets we agreed with Infrastructure and Computational Pathology. We are able to install a new policy plugin, but we cannot change the gateway or the batch schedule this year.

**Gloria Salazar** (Infrastructure), 9:26 AM
The workbook has the four drive options with quoted prices and the current wear readings. The quote is valid until 13 November.

**Beverly Kelly**, 9:34 AM
Thank you both. Dr. Romero, please provide two items by Thursday, 22 October:

1. The cache policy you recommend, as a single Python plugin file that Miguel's team can load into slidecached as it stands.
2. A technical report in PDF. It should explain the cause of the slow opens, compare your policy with the production one and with any established policies you consider relevant across the four drive options, and recommend one policy and one drive option against the targets.

Miguel, Gloria and I will decide on the purchase from the report, so please state the recommendation and its cost at the front. Computational Pathology will also read it, as their batch jobs are affected.

**Miguel Olson**, 9:37 AM
Please include the policy's settings and how you arrived at them. My team will be maintaining it.
