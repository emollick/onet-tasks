**MEMORANDUM**

**To:** Senior Blockchain Engineer, Enterprise Platform Engineering
**From:** Brenda Esposito, Director, Enterprise Platform Engineering, Erieview Steel Corporation
**Copy:** Gary Andrews, Denise Perkins, Kimberly Mejia
**Date:** January 12, 2026
**Subject:** LakeTitle 2026: transaction design and build package

The 2025 LakeTitle channel closes February 27. The 2026 channel must be ready for the first boat on March 25. I need its transaction design and the code and configuration to stand it up, by end of day Friday, January 23.

The 2026 Participation Agreement governs. Where it and last season's practice differ, the Agreement wins. We stay on Hyperledger Fabric 2.5. I do not want a survey of other platforms.

Hand over three things.

1. **Design paper**, `LakeTitle_2026_design.docx`, 12 pages at most. State each decision, the reason, and the Article it answers to. Where an Article cannot be met in full on Fabric 2.5, or a request from the business cannot be granted, say so and say what is left exposed. Take the five cargoes in file MRM-25-118 one at a time: what went wrong on the ledger, and what the 2026 design would have done at each step. Settle the open tonnage in Case 1 and the open amount in Case 3.

2. **Chaincode**, in Go, in a folder `oretitle/`. It is to cover every record on the "2026 records" sheet of the network register. Finished functions, not outlines.

3. **Network configuration**, in a folder `network/`: `configtx.yaml`, `collections_config.json`, and `deploy.sh` with the steps in order, from new channel to committed chaincode. List anything that must be done before the first step, with who does it and by when.

The paper goes to the Architecture Review Board on January 27. The same document then goes to all seven Members for approval, so write it for their lawyers and lenders as well as their engineers. Anything meant for me alone belongs in a separate note.

You will not have the Fabric modules on your machine. We compile and test here. Tell me plainly what you have run and what you have not.

Policies must read the same in the paper, the code and the configuration. I will check.

B. Esposito
