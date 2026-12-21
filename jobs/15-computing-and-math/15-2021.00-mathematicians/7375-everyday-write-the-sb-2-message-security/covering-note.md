Cheryl,

The specification (PG-2026-014, Revision A, 21 pages) and Ruben's test vectors are ready. The design meets R1 to R12 in the frames and the module we have, if the assumptions below hold. I checked the vectors with a second, separately written program; they have not been run on a real AM-20.

**The design**
- Every message is encrypted and authenticated in one step with AES-256-CCM and an 8-byte tag. This adds 13 bytes, which fills the smallest frame exactly.
- Each terminal gets new net keys under keys of its own, so a lost terminal is simply left out.

| | Result | Limit |
|---|---|---|
| Chance of one forged message | 5.9 in a trillion | 1 in a billion |
| Counter wear, busiest console, 10 years | 53,606 | 100,000 |
| Key change on the largest net, start to finish | 112 min | 120 min |
| Slots that change uses over 2 hours | 8.9% | 10% |

**To settle (section 12)**
1. **Lorraine:** After any loss report, Yellowstone Valley has only 8 minutes to make the new regional key, at any hour. Can they do that?
2. **Carl:** Units stop using a key at 100 days, even if that silences a net. Does the committee accept this?
3. **Carl:** Content is hidden, including the message type. But the destination and timing, which stay visible, still let a patient listener guess a position report from a status change. Only a change to the air interface would cure that.
4. **Tessera:** The manual pages don't say how often a key slot can be rewritten. A console may need up to 86,000 loads in 10 years, and R7 depends on the answer. Please get it before consoles are built.
5. **Abigail:** May the console store its terminal list and key dates outside the AM-20? I assumed yes.
6. **Kayla:** The Yellowstone Valley net is full at 164 terminals. Each one added cuts into the 8 minutes.

Ruben can start Monday on sections 3 to 8 and 10. His ten cases keep their IDs. I added seven, for the key messages and the age limit. Where his inputs gave no receiver clock or key start date, I assumed one and marked it in the file.

The "Approved" line is blank for you to fill in.

Andre

Files are in output/:
- PG-2026-014_RevA_SB-2_Message_Security_Specification.docx
- PG-2026-014_RevA_test_vectors.json
