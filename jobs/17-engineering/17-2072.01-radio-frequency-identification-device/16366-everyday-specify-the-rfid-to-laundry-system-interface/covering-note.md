Nicholas,

The interface specification and the sample import file for 9/14 are ready. I checked the file against Corvane's written import rules, but it has not been loaded in PlantLedger. Sean's load will be the first real test.

**How it connects:** ReadBridge writes a file every 2 minutes, and PlantLedger reads it with the Transaction Import you already have. That needs no license, no module and no program in between. A cart posts within about 8 minutes of the tunnel, in time for the manifest.

**What the sample shows for 9/14**
- 9 carts shipped with 1,130 tagged pieces, and 1 more cart is packed (144 pieces).
- 896 soil pieces were counted, 96 new bath blankets went into service and 18 pieces were retired.
- 15 of the day's 44 events are left out. Twelve are server messages and one is the Black Bayou shelf count. One is a cart run without a ticket, then rerun correctly. The last is a soil count with no stop.
- 11 tags could not be counted. Three were on cart 127, which shipped on ticket 0041219, so those pieces are not billed.

**Answers needed** (the build can start without them)
1. **Leilani:** are old-style IV gowns billed as the current IV gown? PlantLedger rejects the old code, so I used its listed replacement, at 0.58 instead of 0.54. That affects 9 gowns shipped on 9/14.
2. **Wanda:** whose soil was the 5:08 pm session on 9/14 (event 118241, 111 pieces)?
3. **Tuan:** what are the five tags that look like ours but aren't in the registry?
4. **Curtis:** can shipping reprint a manifest when a cart is pulled back and recounted? On 9/14, cart 205 left with 18 more pieces than the 13:40 manifest would have shown.

**Watch for at go-live**
- Anything keyed by hand during an outage must be closed in ReadBridge, or it bills twice.
- A cart the door reader misses is never invoiced unless someone keys Ship Cart. The spec gives Curtis that check before each route closes.
- The live job must send only events from 11/2 on, or the pilot history posts too.

Setup dates between 9/29 and 11/2 are my proposals. I set the sample's header time to 9/14 at 21:00 to suit the reset test company. Section 11.2 lists six points the manuals don't settle, four for Sean and two for Ama.

Files are in /work/output:
- ReadBridge_PlantLedger_Interface_Spec.docx
- PLTX_RFID_000001.csv
