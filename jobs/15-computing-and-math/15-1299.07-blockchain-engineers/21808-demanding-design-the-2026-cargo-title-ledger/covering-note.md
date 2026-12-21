Brenda,

The paper, chaincode and network configuration are ready, but the chaincode has never been compiled against the real Fabric modules or run on a peer. I tested it here against stand-in modules I wrote from memory.

**Settle before the paper leaves Erieview**
1. **Huron Line is now an Affiliate.** Erieview went to 60 percent on October 31. Erieview, Vermilion, Old River and Huron Line therefore count as one Member, and every policy rests on that. The paper says so, and I found no Article 2.2 notice. Denise should confirm the count before January 27.
2. **The 2025 override is still live.** Chaincode v1.3 lets an operator certificate release a Bank lien until February 27. The paper does not mention this; I advise withdrawing v1.3 and telling the Bank.

**What you asked me to settle**
- **Case 1: the weight is 58,274.8 LT**, so the bill is 525.8 short. The ledger dropped 25 tickets, never received two and counted six twice. The two that never arrived (50.2 LT together) still need reading off the paper tape.
- **Case 3: the amount is settled to the cent**, but it is only in the restricted schedule. The paper goes to Vermilion, and the figure would reveal Nipigon's price.
- **Gary's request is refused.** If the provisional amount posts with title, one Member's outage could stop title. The amount can be agreed as soon as the bill issues, and payables' clock starts from the title entry.
- **Five provisions cannot be met in full on Fabric 2.5:** 4.3(a), 4.3(c), 5.1, 6.1 and 7.3. Section 6 says what is left exposed.

**Dates**
- **March 17:** the channel must be live by then, not March 25, because the first boat is nominated five to seven days before she loads.
- **January 30:** Superior Assay needs its three weeks' notice by then. Its peer is too old for the new channel.

**What I ran**
- **Chaincode:** all tests pass on a simulated ledger, including the five cases and a replay of all 7,248 ticket transactions from August 14.
- **Policies:** the text matches exactly across the paper, the code and the configuration.
- **`deploy.sh`:** all 13 steps ran, but only with dummy Fabric tools.

**What I did not run**
- **Real Fabric:** no real peer, orderer, CouchDB or `configtxgen`.
- **Certificates:** reading a signer's role from a real certificate is untested.
- **Module versions:** those in `go.mod` are from memory, and there is no `go.sum` yet. Start with `go mod tidy`.

The private note has the rest: what must close on the 2025 channel by February 27, other 2025 bills that need recounting, and my assumptions. The paper is 8 pages and does not name an author; please add one.

Files are in `output/`:
- LakeTitle_2026_design.docx
- oretitle/
- network/ (what must be done first, by whom and by when, is in `BEFORE_FIRST_STEP.md`)
- not_for_circulation/Note_to_B_Esposito.docx (you only)
- not_for_circulation/Case3_restricted_schedule.docx (Erieview and Nipigon commercial desks only)
