# Before step 1 of deploy.sh

Step 1 is planned for **Monday, March 2, 2026**. The channel has to be live by
**Tuesday, March 17**, not March 25: boats are nominated five to seven days
before they load, and the first one loads on the evening of March 25. Each item
below must be done before step 1 unless the last table says otherwise.

| # | What | Who | By |
|---|------|-----|----|
| 1 | Confirm in writing which Members are Affiliates (Articles 1.1 and 2.3). The policies count Erieview, Vermilion, Old River and Huron Line as one Member. | D. Perkins, as counsel to the Network Secretary | Mon Jan 26 |
| 2 | Give Superior Assay its three weeks' notice, once, for everything: peer to 2.5.9 and CouchDB to 3.3 by Feb 25, then steps 3 to 13 from March 2 to 6. | K. Mejia | Fri Jan 30 |
| 3 | Run `go mod tidy`, `go mod vendor`, `go build`, `go test` in `oretitle/` with the real Fabric modules. Confirm the versions in `go.mod`. Commit `go.sum` and `vendor/`. | Enterprise Platform Engineering | Fri Feb 6 |
| 4 | Run the chaincode and all 13 steps on a test network of four Members and five ordering nodes, including the loss of each Member in turn. | Enterprise Platform Engineering with K. Mejia | Fri Feb 20 |
| 5 | Approve the design paper and the source. Article 5.1 needs three of the four Members; aim for all seven signatories. | All Members | Fri Feb 13 |
| 6 | Build the new ordering nodes: `osn3.stv` at Strongsville; `osn0.clb` at Columbus and `osn1.clb` at Cincinnati; `osn0.npp` at Thunder Bay. Confirm host names (the new ones are proposed here), channel participation on, admin port 9443. | K. Mejia; Lakes Bank; Nipigon | Fri Feb 20 |
| 7 | Issue and exchange the MSP folders for `LakesBankOrdererMSP` and `NipigonOrdererMSP`, and TLS certificates for all five ordering nodes. Open port 7050 between the five and from every peer. | Lakes Bank; Nipigon; K. Mejia | Fri Feb 20 |
| 8 | Upgrade the Superior Assay peer (2.4.9 to 2.5.9, CouchDB 3.2 to 3.3). A 2.4 peer cannot run on the 2026 channel. Recommended at the same time: Lakes Bank peers 2.5.6 to 2.5.9. | Superior Assay's contractor; Lakes Bank | Wed Feb 25 |
| 9 | Move Erieview's outage off the third Saturday night: it overlaps Lakes Bank's Sunday outage from 01:00 to 04:00, and with both gone ordering stops. Patch the two Erieview ordering nodes on different days. Ask Lakes Bank to do the same with its two, and with its two peers. | K. Mejia; Lakes Bank | Fri Feb 20 |
| 10 | Synchronize every peer host to a time source that its own Member chooses. | Each Member; K. Mejia for the four she runs | Fri Feb 27 |
| 11 | Check that NodeOUs are enabled in every MSP. Enroll Authorized Signers with `lt.role` in the certificate. Send the list of names to all Members. | Each Member's certificate administrator | Fri Feb 27 |

## Not needed for step 1, but with their own dates

| # | What | Who | By |
|---|------|-----|----|
| 12 | Enter or discharge everything still open on `orecustody25`, then close it to new transactions (Article 10.1). | K. Mejia; D. Perkins for the open cases | 23:59 Fri Feb 27 |
| 13 | Change the scale terminals to call `postTicket` with the new arguments, and give the loadmaster a way to post missed tickets from the paper tape. Confirm the ID of every scale and its first ticket number. | J. Cole with Vermilion, Nipigon and Old River | Fri Mar 13 |
| 14 | Set every title desk, the masters' terminal and the Bank's desk to reach the peers of two Members, so that the loss of one does not stop them (Article 4.4). | Each Member; K. Mejia | Fri Mar 13 |
| 15 | Survey PILE_LMD-1. Vermilion and Lakes Bank agree the opening balance in writing. Do not carry over the 2025 ledger balance: the same fault that shortened the bill in Case 1 also misstated the stockpile. | Superior Assay; Vermilion; Lakes Bank | Mon Mar 16 |
| 16 | Submit `openStockpile` and `openScale`. | Loading producers; Old River | Tue Mar 17 |
| 17 | Schedule `recordLapse` fifteen minutes before each lapse, on two machines run by different Members, and the weekly look at `erasureCalendar`. | K. Mejia; Lakes Bank | Tue Mar 17 |
