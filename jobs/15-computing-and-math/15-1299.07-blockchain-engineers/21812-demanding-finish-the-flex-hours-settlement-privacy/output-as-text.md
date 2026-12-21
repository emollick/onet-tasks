# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FlexHours\_protocol\_v1.0.docx

[Open the file](output/FlexHours_protocol_v1.0.docx) · Word document, 140 KB

**Flex Hours settlement protocol**

Version 1.0. Vermilion Power & Light Company. For issue 5 June 2026.

This replaces the version 0.4 working draft of 6 January 2026. It applies from the 2026-27 Season on the new channel flexhours-s2.

| **If you are**                                   | **Read**                                                                                                          |
|--------------------------------------------------|-------------------------------------------------------------------------------------------------------------------|
| Writing the chaincode (Graciela Friedman’s team) | Sections 3 to 9, 13 and the appendices. Section 8 is the chaincode; sections 4 to 6 are the mathematics it calls. |
| Doris Oliver, or Commission staff                | Sections 1, 2 and 7, then section 10, which sets out why it holds up and what it does not do.                     |
| Meter Data Operations                            | Sections 3 and 6.6, and Appendix C, which lists the changes needed to MDMS-P-118.                                 |
| Platform Ops                                     | Sections 8.4, 9 and 11.                                                                                           |

“Must” marks a requirement. The Python reference code and the test vectors issued with this document follow the same section numbers. If the code and this document disagree, this document governs and the difference should be reported as a defect.

#### 1. What the protocol does

Flex Hours pays aggregators for energy their customers do not use during an event. The Company has the meter data and the aggregators do not. The protocol lets an aggregator confirm the amount it is paid without seeing what any one customer used.

For every customer and every event the Company puts a **commitment** to the baseline and a commitment to the actual reading on the shared ledger. A commitment is a sealed number: nobody can read it, and the Company cannot change it later. The Company then posts a proof that each customer’s credit was worked out by the Rider FH rule from those two sealed numbers, including the rule that a customer who used more than the baseline counts as zero. The credits are added up while still sealed. Only the aggregator being paid, and Commission staff, are told the total, together with a proof that it is the right one.

|                       | **Can check**                                                                                                                                             | **Cannot see**                                                                               |
|-----------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------|
| Aggregator being paid | Every enrolled customer is counted once. Baselines were fixed before the event notice. Each credit follows Rider FH. The total and the payment are right. | Any customer’s baseline, usage or credit, or whether a given customer cut back or went over. |
| Other aggregators     | The same, except that they are not told the total or the payment.                                                                                         | Everything above, and the total. They see numbered places on a list, not meter numbers.      |
| Commission staff      | Everything above for every aggregator, and any single reading they ask to have opened.                                                                    | Nothing is closed to them: they ask for a record and can check that the answer is true.      |
| Customer              | On request, that the sealed reading is the one on the bill.                                                                                               | Other customers’ data.                                                                       |
| The Company           | Not applicable. It reads the meters and sees everything.                                                                                                  |                                                                                              |

**What it does not prove.** It proves the sums, not the meters. If the Company committed to a wrong reading, the proof would pass on the wrong reading. The check on that is staff or the customer asking for the record to be opened (section 6.5).

#### 2. Parties, and what each is trusted with

| **Party**                        | **Code**                                         | **Runs a peer**                  | **Role**                                                                                         |
|----------------------------------|--------------------------------------------------|----------------------------------|--------------------------------------------------------------------------------------------------|
| The Company                      | VPL                                              | Two                              | Head-end makes commitments and proofs. HSM holds the blinding keys. Endorses everything.         |
| Participating Aggregators (five) | Three capital letters, for example NBF, HES, TPL | One each, in its own data center | Endorses its own settlements, so its peer runs every check. Receives its own roster and packets. |
| Commission staff                 | STAFF                                            | One, read only                   | Receives every packet. Never endorses.                                                           |

The design assumes that the Company may want a credit to be too low or too high, that any member may try to learn about customers from everything it holds, and that members keep their ledger copies for ten years or more and cannot be made to delete them. It does not assume that members are honest with each other.

#### 3. The life of an event

(picture)

| **When (Central time)**          | **Function**                  | **What happens**                                                                                                                                                                                                                             |
|----------------------------------|-------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Season start; enrollment changes | PutRoster                     | The Company lists the aggregator’s customers as numbered slots. A file tying slots to meter numbers goes to that aggregator and to staff by mailbox. The aggregator checks that everyone it enrolled is there, once, and nobody else.        |
| Day before, 14:00 to 15:00       | PutEvent, PostBase, CloseBase | One baseline commitment for every slot on the latest roster, then the list is closed. All of it must be on the ledger before the Event Notice goes at 15:00. The pilot posted baselines the day after the event, so nobody could check this. |
| Next day, 10:00 to 12:00         | PostRead                      | One commitment per slot. A slot with no usable read is marked PROVISIONAL (codes R02 and R03 in MDMS-P-118).                                                                                                                                 |
| Up to day 8                      | PostRead                      | Corrections, as a new revision with the code. If there is still no read on day 8, a SUBSTITUTE reading equal to the baseline is posted, which credits nothing, and the true reading is handled as a later correction.                        |
| Day 9                            | PostCredit, Settle            | Credit proofs for every slot, in batches. The release gate (section 7) is applied. The packet is sent by mailbox, then the settlement record is posted.                                                                                      |
| Within 2 business days           | Ack                           | The aggregator checks the packet and answers OK or DISPUTE.                                                                                                                                                                                  |
| Within 15 business days          |                               | Payment. Disputes are settled by staff having the records in question opened.                                                                                                                                                                |
| Up to 24 months                  | PostRead, PostCredit          | Corrections after settlement are carried into the aggregator’s next settlement (section 6.6).                                                                                                                                                |

Day 9 and day 8 count calendar days from the event, as in the pilot. Event records become visible to members up to an hour before the notice; section 14 lists this as accepted.

#### 4. Building blocks

##### 4.1 Group

NIST P-256 (secp256r1), written additively. p is the field prime, q the group order, G the standard base point. A scalar is an integer from 0 to q − 1. Both the HSM and the Go standard library support the curve, and no other curve is used.

##### 4.2 Encodings

- **Point:** SEC1 compressed, 33 bytes (02 or 03, then x as 32 bytes big-endian). A decoder must reject any other length or prefix, x ≥ p, and any x with no point on the curve. The point at infinity is never valid in a record or a proof. Where an announcement inside a hash happens to be infinity it is written as 33 zero bytes.

- **Scalar:** 32 bytes big-endian. A decoder must reject a value ≥ q.

- **In JSON:** bytes are lower-case hexadecimal. Integers are JSON numbers, except M, which is a decimal string with no leading zeros and a minus sign if negative. Reject unknown or repeated fields.

- **LP(x):** the length of x as 2 bytes big-endian, then x. Strings are ASCII. Integers inside a hash are decimal strings.

##### 4.3 Second generator H

H is made by hashing a label straight to a curve point with RFC 9380, suite P256_XMD:SHA-256_SSWU_RO\_, so that nobody knows a number h with H = h·G. Everything in section 10 that concerns the Company’s honesty depends on this.

> msg = VPL-FLEXHOURS-S2-H  
> DST = FLEXHOURS-1.0-with-P256_XMD:SHA-256_SSWU_RO\_  
> H = 02393f4bfa6deea2552f61e7eb414785ba9997b56819f5cb6d2ac26493d20ca692

The chaincode holds H as a constant and does not need hash-to-curve code. Anyone can recompute it with the reference code, which also reproduces two of the points published in the RFC.

**Never** make H as (hash of a label)·G. Version 0.4 did, and the hash is then exactly the number nobody is supposed to know.

##### 4.4 Commitments and blinding

> C = v·G + r·H  
>   
> v whole Wh, 0 ≤ v \< 2^25, CT multiplier already applied  
> r = HMAC-SHA-512(K, m) read as a big-endian integer, mod q  
> m = LP("FLEXHOURS-1.0") \|\| LP("BLIND") \|\| LP(channel) \|\| LP(season) \|\| LP(agg)  
> \|\| LP(event_id) \|\| LP(slot) \|\| LP(kind) \|\| LP(rev) \|\| LP(salt)  
> K 32-byte blinding key of that slot for that season, made in the HSM  
> kind "B" baseline, "A" actual, "X" credit  
> salt 16 new random bytes from the HSM for every record, stored in the record

**Every record must have its own blinding.** The salt guarantees it even if a transaction fails and is sent again at the same revision: Fabric keeps failed transactions in the block, so two attempts with the same r and different values would be as harmful as the repeated blinding in 0.4. Always draw a new salt; never resend an old one with a new value. If r is 0, draw again.

K must not be the key that authenticates the meter’s reads, and must not be derived from it. The salt is public. Without K it is of no use.

25 bits are needed, not 24. A 6 MW customer for four hours is 24,000,000 Wh; 2^24 is 16,777,216 and 2^25 is 33,554,432.

##### 4.5 Hash to scalar

> Hs(tag, f1, ..., fn) = SHA-512( LP("FLEXHOURS-1.0") \|\| LP(tag) \|\| LP(f1) \|\| ... \|\| LP(fn) )  
> read as a big-endian integer, mod q

#### 5. The credit proof

##### 5.1 What is proved

For one slot and one event, let C_B and C_A be the latest commitments to baseline b and actual a. The Company publishes X, a commitment to the credit c, and proves that c = max(0, b − a) without showing b, a, c, or which case applied. Both sides derive:

> D = C_B − C_A commits to d = b − a  
> T = 2·X − D commits to t = 2c − d

Two facts are proved. **(i)** Either X commits to 0, or X − D commits to 0: so c = 0 or c = d. **(ii)** T commits to a number from 0 to 2^25 − 1. If c = 0 then t = −d, so d ≤ 0. If c = d then t = d, so d ≥ 0. Either way c = max(0, d). One range proof does the work of two, because t is the absolute difference.

For (ii), t is written in 25 bits. C_1 to C_24 are commitments to bits 1 to 24. The commitment to bit 0 is not sent; both sides derive it, which forces the bits to add up to t:

> C_0 = T − (2·C_1 + 4·C_2 + ... + 2^24·C_24)

That gives 26 either/or statements, each of the form “I know r with Y0 = r·H, or I know r with Y1 = r·H”:

| **i**   | **Y0** | **Y1**  | **True when**             |
|---------|--------|---------|---------------------------|
| 0 to 24 | C_i    | C_i − G | bit i is 0, or bit i is 1 |
| 25      | X      | X − D   | c is 0, or c is d         |

##### 5.2 Making the proof

> input ctx, b, r_B, a, r_A, r_X  
> d = b − a; c = max(0, d); t = \|d\|; stop if t ≥ 2^25  
> X = c·G + r_X·H; r_D = r_B − r_A; r_T = 2·r_X − r_D (mod q)  
> for i = 1..24: r_i = nonce; C_i = bit_i(t)·G + r_i·H  
> r_0 = r_T − (2·r_1 + 4·r_2 + ... + 2^24·r_24) (mod q)  
>   
> for each statement i = 0..25, with true side w and known blinding ρ:  
> i ≤ 24: w = bit_i(t), ρ = r_i  
> i = 25: w = 0 if c = 0, else 1 ρ = r_X if w = 0, else r_X − r_D  
> draw k, e', s' (three nonces, in this order)  
> K_w = k·H  
> K\_(1−w) = s'·H − e'·Y\_(1−w) (the false side, simulated)  
>   
> e = Hs("CREDIT", H, ctx\[0..7\], C_B, C_A, X, C_1..C_24, K_0,0, K_0,1, ..., K_25,0, K_25,1)  
>   
> for each i: e_w = e − e'; s_w = k + e_w·ρ; e\_(1−w) = e'; s\_(1−w) = s' (mod q)  
> send e_0, s_0, s_1

ctx is eight strings in this order: channel, season, agg, event_id, slot, base_rev, read_rev, credit_rev. Points enter the hash in the 33-byte form. The nonces in the order drawn are listed in the vectors so that an implementation can be compared step by step.

##### 5.3 Checking the proof

> reject (E02) unless the length is 3,353 and every point and scalar decodes  
> D = C_B − C_A; T = 2·X − D; C_0 = T − sum of 2^i·C_i for i = 1..24  
> for each statement i = 0..25:  
> e_1 = e − e_0 (mod q)  
> K_i,0 = s_0·H − e_0·Y0  
> K_i,1 = s_1·H − e_1·Y1  
> accept only if Hs("CREDIT", H, ctx, C_B, C_A, X, C_1..C_24, K_0,0 ... K_25,1) = e,  
> otherwise reject (E07)

The checker must build ctx, C_B and C_A from ledger state, not from anything the caller supplies. Compute the sum for C_0 from the top down: start at infinity; for i = 24 to 1, add C_i, then double.

##### 5.4 Nonces

Each proof draws 102 nonces: 24 bit blindings and 3 for each of the 26 statements. Each must be uniform from 1 to q − 1, from the HSM’s generator, used once and discarded. A nonce used twice gives away the blinding factor. The vectors use a seeded stream so that they can be rebuilt; that stream must never reach production.

##### 5.5 Byte layout

| **Offset** | **Length** | **Content**                                   |
|------------|------------|-----------------------------------------------|
| 0          | 33         | X                                             |
| 33         | 792        | C_1 to C_24, 33 bytes each                    |
| 825        | 32         | e                                             |
| 857        | 2,496      | For i = 0 to 25: e_0, s_0, s_1, 32 bytes each |
|            | **3,353**  | **Total per slot and event, fixed**           |

#### 6. Settlement

##### 6.1 The amount

> M = sum over items of sign × rate × credit in Wh in thousandths of a cent  
> cents_due = M / 1000, to the nearest cent, exact halves away from zero  
> C_M = sum over items of sign × rate × X a point; anyone can compute it

rate is whole cents per kWh from the event record: 210 for the 2026-27 Season, 350 for the pilot. Only M is ever disclosed. Rider FH says “rounded to the nearest cent” without covering an exact half cent; halves away from zero is this document’s rule.

##### 6.2 Items

In an ordinary settlement the items are the event’s slots, each with sign +1. A settlement may also have carry items (section 6.6). The chaincode builds the list from ledger state. The digest is SHA-256 over the following, with items sorted ascending by (season, event_id, slot, credit_rev, sign), strings by byte value and numbers by size:

> LP("FLEXHOURS-1.0") \|\| LP("ITEMS") \|\| for each item:  
> LP(season) \|\| LP(event_id) \|\| LP(slot) \|\| LP(credit_rev) \|\| LP(sign) \|\| LP(rate)  
>   
> sign is "+1" or "-1"

##### 6.3 The packet

The packet is a JSON file sent by mTLS mailbox to the aggregator being paid and to Commission staff, and to nobody else. It carries the amount and a proof that the Company knows ρ with C_M − M·G = ρ·H:

> ρ = sum of sign × rate × r_X (mod q); k = nonce; K = k·H  
> e = Hs("SETTLE", H, channel, season, agg, settlement_id, items_digest, C_M, M, K)  
> s = k + e·ρ (mod q)

| **Field**                                  | **Content**                                                                |
|--------------------------------------------|----------------------------------------------------------------------------|
| protocol, type                             | FLEXHOURS-1.0, SETTLEMENT                                                  |
| channel, season, agg                       | As on the ledger                                                           |
| settlement_id                              | \<event_id\>/\<agg\>/1, or CARRY-\<n\>/\<agg\>/1 when there is no event    |
| event_id                                   | The event, or null                                                         |
| items_digest, C_M                          | As on the ledger                                                           |
| M                                          | Decimal string                                                             |
| cents_due, prior_paid_cents, cents_payable | Integers. Payable is due less prior. Prior is 0 except for restated events |
| e, s                                       | The proof, 32 bytes each                                                   |
| salt                                       | 32 random bytes                                                            |

**The amount, e and s must never go on the ledger, and nor may an unsalted hash of the amount.** M has few enough possible values that anyone holding e and s, or a plain hash, could try them all until one fits. The same goes for publishing the sum of blinding factors as 0.4 did. The ledger holds only C_M, which gives nothing away, and the SHA-256 of the packet file, which is safe because of the salt. A Fabric private data collection must not be used as a substitute without a salt in the value, because Fabric puts a hash of the value on the channel.

##### 6.4 What the aggregator checks

> 1\. The SHA-256 of the packet file equals packet_sha256 in the SETTLE record.
>
> 2\. protocol, channel, season, agg, event_id, items_digest, C_M and prior_paid_cents equal the ledger’s.
>

… (the rest is in the original file)

## internal\_figures/pilot\_18\_results.csv

[Open the file](output/internal_figures/pilot_18_results.csv) · CSV table, 1 KB

| event\_id | aggregator | customers | net\_wh\_paid\_on | credited\_wh\_1\_0 | paid\_usd | due\_usd\_1\_0 | difference\_usd | proofs\_verified |
|---|---|---|---|---|---|---|---|---|
| FH-01 | Northbeam Flex | 48 | 282354 | 289984 | 988.24 | 1014.94 | 26.70 | 48 |
| FH-01 | Harborline Energy Services | 21 | 103612 | 106622 | 362.64 | 373.18 | 10.54 | 21 |
| FH-01 | Twin Ports Load Partners | 43 | 542118 | 544374 | 1897.41 | 1905.31 | 7.90 | 43 |
| FH-02 | Northbeam Flex | 48 | 316227 | 318156 | 1106.79 | 1113.55 | 6.76 | 48 |
| FH-02 | Harborline Energy Services | 21 | 107526 | 109815 | 376.34 | 384.35 | 8.01 | 21 |
| FH-02 | Twin Ports Load Partners | 43 | 513151 | 521071 | 1796.03 | 1823.75 | 27.72 | 43 |
| FH-03 | Northbeam Flex | 48 | 286441 | 296651 | 1002.54 | 1038.28 | 35.74 | 48 |
| FH-03 | Harborline Energy Services | 21 | 112086 | 112086 | 392.30 | 392.30 | 0.00 | 21 |
| FH-03 | Twin Ports Load Partners | 43 | 584964 | 586608 | 2047.37 | 2053.13 | 5.76 | 43 |
| FH-04 | Northbeam Flex | 48 | 281166 | 306874 | 984.08 | 1074.06 | 89.98 | 48 |
| FH-04 | Harborline Energy Services | 21 | 109970 | 113012 | 384.90 | 395.54 | 10.64 | 21 |
| FH-04 | Twin Ports Load Partners | 43 | 641213 | 653688 | 2244.25 | 2287.91 | 43.66 | 43 |
| FH-05 | Northbeam Flex | 48 | 262267 | 271840 | 917.93 | 951.44 | 33.51 | 48 |
| FH-05 | Harborline Energy Services | 21 | 94054 | 99265 | 329.19 | 347.43 | 18.24 | 21 |
| FH-05 | Twin Ports Load Partners | 43 | 521144 | 522138 | 1824.00 | 1827.48 | 3.48 | 43 |
| FH-06 | Northbeam Flex | 48 | 245555 | 253744 | 859.44 | 888.10 | 28.66 | 48 |
| FH-06 | Harborline Energy Services | 21 | 99477 | 102240 | 348.17 | 357.84 | 9.67 | 21 |
| FH-06 | Twin Ports Load Partners | 43 | 467841 | 475114 | 1637.44 | 1662.90 | 25.46 | 43 |

## internal\_figures/Pilot\_final\_credits\_INTERNAL.xlsx

[Open the file](output/internal_figures/Pilot_final_credits_INTERNAL.xlsx) · Excel workbook, 12 KB

**Sheet: Final credits**

| Flex Hours pilot: final credit for each event and aggregator, protocol 1.0 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| INTERNAL. Customer energy usage data under CEUD-07. Do not send this workbook to an aggregator or post any of it to the ledger. See the third tab. |   |   |   |   |   |   |   |
| Credit rate (\$/kWh) |   | 3.5 |   |   |   |   |   |
| Event | Date | Aggregator | Paid on (net kWh) | Paid (\$) | Credited curtailment (kWh) | Final credit (\$) | Still owed (\$) |
| FH-01 | 14 Jan 2026 | Northbeam Flex | 282.354 | 988.24 | 289.984 | 1014.94 | 26.7 |
| FH-01 | 14 Jan 2026 | Harborline Energy Services | 103.612 | 362.64 | 106.622 | 373.18 | 10.54 |
| FH-01 | 14 Jan 2026 | Twin Ports Load Partners | 542.118 | 1897.41 | 544.374 | 1905.31 | 7.9 |
| FH-02 | 22 Jan 2026 | Northbeam Flex | 316.227 | 1106.79 | 318.156 | 1113.55 | 6.76 |
| FH-02 | 22 Jan 2026 | Harborline Energy Services | 107.526 | 376.34 | 109.815 | 384.35 | 8.01 |
| FH-02 | 22 Jan 2026 | Twin Ports Load Partners | 513.151 | 1796.03 | 521.071 | 1823.75 | 27.72 |
| FH-03 | 27 Jan 2026 | Northbeam Flex | 286.441 | 1002.54 | 296.651 | 1038.28 | 35.74 |
| FH-03 | 27 Jan 2026 | Harborline Energy Services | 112.086 | 392.3 | 112.086 | 392.3 | 0 |
| FH-03 | 27 Jan 2026 | Twin Ports Load Partners | 584.964 | 2047.37 | 586.608 | 2053.13 | 5.76 |
| FH-04 | 5 Feb 2026 | Northbeam Flex | 281.166 | 984.08 | 306.874 | 1074.06 | 89.98 |
| FH-04 | 5 Feb 2026 | Harborline Energy Services | 109.97 | 384.9 | 113.012 | 395.54 | 10.64 |
| FH-04 | 5 Feb 2026 | Twin Ports Load Partners | 641.213 | 2244.25 | 653.688 | 2287.91 | 43.66 |
| FH-05 | 18 Feb 2026 | Northbeam Flex | 262.267 | 917.93 | 271.84 | 951.44 | 33.51 |
| FH-05 | 18 Feb 2026 | Harborline Energy Services | 94.054 | 329.19 | 99.265 | 347.43 | 18.24 |
| FH-05 | 18 Feb 2026 | Twin Ports Load Partners | 521.144 | 1824 | 522.138 | 1827.48 | 3.48 |
| FH-06 | 4 Mar 2026 | Northbeam Flex | 245.555 | 859.44 | 253.744 | 888.1 | 28.66 |
| FH-06 | 4 Mar 2026 | Harborline Energy Services | 99.477 | 348.17 | 102.24 | 357.84 | 9.67 |
| FH-06 | 4 Mar 2026 | Twin Ports Load Partners | 467.841 | 1637.44 | 475.114 | 1662.9 | 25.46 |
| Total |   |   | 5571.17 | 19499.1 | 5683.28 | 19891.5 | 392.43 |
| Final credit is the tariff sum of max(0, baseline less actual) for each customer, times the rate, to the nearest cent. The pilot paid on baseline less actual added across customers, so extra usage by one reduced the credit for others. |   |   |   |   |   |   |   |
| Sources: MDMS extract FH-PILOT-2026-R3 for credits, SETTLE records in the pilot ledger export for amounts paid. |   |   |   |   |   |   |   |

**Sheet: Season by aggregator**

| Season total for each aggregator, and whether the correction may be told to it |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| INTERNAL |   |   |   |   |   |   |   |
| Aggregator | Paid (\$) | Final credit (\$) | Still owed (\$) | Customers behind the correction | Largest one’s share | Passes 15/15 | Action |
| Northbeam Flex | 5859.02 | 6080.37 | 221.35 | 17 | 0.1475 | Yes | Send season statement and pay, once the Privacy Office agrees |
| Harborline Energy Services | 2193.54 | 2250.64 | 57.1 | 6 | 0.3194 | No | Do not state or pay separately. Accrue, and bring into the first season 2 settlement |
| Twin Ports Load Partners | 11446.5 | 11560.5 | 113.98 | 16 | 0.1343 | Yes | Send season statement and pay, once the Privacy Office agrees |
| Total | 19499.1 | 19891.5 | 392.43 |   |   |   |   |
| Each aggregator already holds its net total for every event, from the ledger. Its final credit less that net is the usage above baseline of the customers who went over. That is the figure tested here. |   |   |   |   |   |   |   |

**Sheet: What may go out**

| What may be sent or posted |   |   |
|---|---|---|
| You asked for | Answer | Why |
| A statement to each aggregator with its final credit for each event | No, for all 18 event figures | Each aggregator can subtract the net total it already has. In every event, what is left is usage above baseline for too few customers (0 to 8), so it fails 15/15. |
| A season total instead | Yes for Northbeam and Twin Ports, each to itself only. No for Harborline | Over the season the correction covers 17 and 16 customers, none over 15 percent. For Harborline it covers 6. |
| The same figures on the pilot ledger before June 30 | No, not even the season totals | The ledger is read by all three aggregators and cannot be undone. The program total is public in Attachment B, so any two season totals give away the third. Closing the books does not need a ledger entry. |
| Harborline’s correction | Accrue it; settle it inside the first season 2 settlement | Paying it on its own states the figure. Mixed into an event with about 260 or more customers it passes, and Harborline can still check the total. Rider FH allows 24 months (from January 14, 2028 for the first event). |

## Memo\_Flex\_Hours\_1.0.docx

[Open the file](output/Memo_Flex_Hours_1.0.docx) · Word document, 40 KB

**Memo: Flex Hours protocol 1.0**

**To:** Brenda Wood, Joe Reynolds, Doris Oliver **From:** **Date:** **Internal**

Version 1.0 is finished and ready for the chaincode team. It fixes faults in the draft that also affected the pilot. Three things need your attention: **the pilot released some customer data that it should not have, its settlement checks did not prove what we said they did, and it underpaid the aggregators by \$392.43 in all** (paid \$19,499.06, due \$19,891.49).

##### What can be said about season 2, in plain words

“An aggregator can check that every customer it enrolled was counted once, that baselines were set before the event was called, that the tariff was applied to each customer, and that its total and payment are right. No aggregator can see what any customer used, or whether a customer cut back. Commission staff can ask for any single reading and can tell if the answer is false.”

Two cautions. Vermilion itself still sees everything, because we read the meters. And the proofs cover our arithmetic, not the accuracy of a meter. Please do not say any of this about the pilot.

##### What changes from Clyde’s draft

| **Draft 0.4**                                                 | **Version 1.0**                                                      | **Why it matters**                                                            |
|---------------------------------------------------------------|----------------------------------------------------------------------|-------------------------------------------------------------------------------|
| A public constant was built so that its secret was public too | Rebuilt by a published standard method                               | Under 0.4 we could have passed the check with any total.                      |
| A corrected reading reused the same scrambling value          | New value for every record                                           | Comparing the two records revealed the change.                                |
| Credit was baseline less actual, added across customers       | Each customer’s credit stops at zero, with proof                     | This is what Rider FH says. It is the cause of the underpayment.              |
| Totals posted for all members to see                          | Sent only to the aggregator being paid and staff, if they pass 15/15 | A ledger posting is a release.                                                |
| Encrypted readings kept on the ledger; meter numbers shown    | Neither is on the ledger. Staff ask for a record and can verify it   | Members keep copies for ten years or more. Encryption may not last that long. |
| Baselines posted the day after                                | Posted before the event notice                                       | Lets others see they were not adjusted.                                       |

##### Where the pilot stands

- **Figures.** All 1,344 final readings on the ledger match the MDMS. I found no sign that any total was altered. But the pilot’s checks could not have shown it if one had been. 17 of the 18 settlements were short; one was right. All 18 have been re-run under 1.0 and pass.

- **Release of customer data (CEUD-07 section 5).** For 16 customers, one reading each can be worked out from the ledger alone: actual usage for 11, and curtailment for 5. I did it without any key. Separately, the six Twin Ports event totals were visible to the other two aggregators although one customer made up more than 15 percent of each. Aggregators hold their own copies, so none of this can be pulled back. The details Doris needs are in the attached notice. I do not know whether anyone has looked.

- **Keys.** The “retired” pilot meter keys still open every pilot reading. The key file should come off shared folders now. I used it only to check the ledger against the MDMS; nothing handed over contains it.

- **Attachment B.** Filled in, with everything Order Point 6 requires. Beyond that, 15/15 allows only baseline and actual for Harborline and Hermantown. Every other choice exposes a small group or one large customer by subtraction. Staff can see the rest under the protective order.

- **Anita’s request.** Final credits for all 18 are in her workbook. They cannot go on the pilot ledger, or to aggregators by event: set beside the totals already posted, each shows a few customers’ extra usage. Northbeam and Twin Ports can each have one season figure. Harborline cannot (decision 2).

##### Decisions

|     | **Decision**                                                                                   | **Recommendation**                                                                                                                                                                                                                                               | **Who**     | **By**                                                                             |
|-----|------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------|------------------------------------------------------------------------------------|
| 1   | Notice to the affected customers, and what to ask of the aggregators                           | Privacy Office to decide from the notice. Ask the aggregators for written confirmation that they have not worked out, and will not work out, any reading.                                                                                                        | Doris       | The notice must reach her within two business days of finding; decision after that |
| 2   | How to correct Harborline’s pilot credit. Paid alone, it fails 15/15; Rider FH says it is owed | Pay it inside Harborline’s first season 2 settlement, where it is mixed with a full event and can still be checked. The alternative is written consent from the customers concerned. Northbeam and Twin Ports can be paid once Doris agrees to their statements. | Doris, Joe  | Before statements go out; first correction window closes January 14, 2028          |
| 3   | What to tell the Commission about the pilot                                                    | Tell staff that the pilot checks were not proof and that credits were short, and offer them the records. Attachment B shows credits due above credits paid, so the question will come.                                                                           | Brenda, Joe | Before Attachment B is filed                                                       |
| 4   | A season 2 total that fails 15/15                                                              | Allow it to be held and added to the next one. That may miss Rider FH’s 15 business days, so settle it with staff first. The mill must sign the data addendum before its first event.                                                                            | Joe, Doris  | Before November 1                                                                  |
| 5   | Old pilot keys, and the staff key that opens the encrypted readings                            | Restrict them now. Destroy them in April 2028, after the correction window, and ask staff to do the same.                                                                                                                                                        | Doris       | Restrict now                                                                       |

Joe: before filing, remove the “What we need” tab and the “DRAFT shell” line from the Attachment B file. I left both as you wrote them.

## Privacy\_notice\_pilot\_ledger\_INTERNAL.docx

[Open the file](output/Privacy_notice_pilot_ledger_INTERNAL.docx) · Word document, 39 KB

#### Notice to the Privacy Office under CEUD-07 section 5

**To:** Doris Oliver, Privacy Officer **From:** **Date sent:**

**Subject:** customer energy usage data readable on the Flex Hours pilot ledger

CEUD-07 asks for this within two business days of finding it. This document has names of records and meters but no usage values. Please keep it inside the Company.

##### 1. What went out

**A. One reading for each of 16 customers.** When a reading was corrected, the pilot posted a second sealed record using the same scrambling value as the first. The difference between the two records is the change in the reading, and a laptop finds it in seconds. The first value is known from the reason code, so the reading follows. This was confirmed for all 16 from the ledger export alone, without the meter keys, and checked against the MDMS.

| **Event** | **Participant** | **Meter** | **Aggregator**             | **Rate class**        | **Code** | **What can be worked out**                                                           |
|-----------|-----------------|-----------|----------------------------|-----------------------|----------|--------------------------------------------------------------------------------------|
| FH-01     | FHP-1180        | 41717538  | Twin Ports Load Partners   | Residential           | R02      | Actual usage                                                                         |
| FH-01     | FHP-1213        | 41365316  | Northbeam Flex             | Residential           | R03      | Curtailment (baseline less actual)                                                   |
| FH-01     | FHP-1265        | 41304135  | Northbeam Flex             | Residential           | R02      | Actual usage                                                                         |
| FH-02     | FHP-1017        | 43059871  | Twin Ports Load Partners   | Small General Service | R02      | Actual usage                                                                         |
| FH-02     | FHP-1122        | 41357207  | Northbeam Flex             | Residential           | R03      | Curtailment (baseline less actual)                                                   |
| FH-02     | FHP-1266        | 41406256  | Twin Ports Load Partners   | Residential           | R03      | Curtailment (baseline less actual)                                                   |
| FH-03     | FHP-1031        | 43023106  | Northbeam Flex             | Small General Service | R01      | Actual usage, once the CT multiplier is guessed; only one multiplier in service fits |
| FH-03     | FHP-1064        | 41419469  | Harborline Energy Services | Residential           | R02      | Actual usage                                                                         |
| FH-03     | FHP-1185        | 47700653  | Twin Ports Load Partners   | Large General Service | R01      | Actual usage, once the CT multiplier is guessed; only one multiplier in service fits |
| FH-05     | FHP-1036        | 41619419  | Northbeam Flex             | Residential           | R02      | Actual usage                                                                         |
| FH-05     | FHP-1189        | 41591008  | Northbeam Flex             | Residential           | R03      | Curtailment (baseline less actual)                                                   |
| FH-05     | FHP-1243        | 43083922  | Twin Ports Load Partners   | Small General Service | R02      | Actual usage                                                                         |
| FH-05     | FHP-1375        | 41695472  | Twin Ports Load Partners   | Residential           | R02      | Actual usage                                                                         |
| FH-05     | FHP-1396        | 43086001  | Northbeam Flex             | Small General Service | R02      | Actual usage                                                                         |
| FH-06     | FHP-1094        | 41858221  | Harborline Energy Services | Residential           | R03      | Curtailment (baseline less actual)                                                   |
| FH-06     | FHP-1124        | 41676243  | Harborline Energy Services | Residential           | R02      | Actual usage                                                                         |

**B. Six group totals.** Each settlement put the aggregator’s net curtailment and payment on the ledger. For Twin Ports Load Partners, one Large General Service customer (meter 47700422) made up between 15.5 and 19.6 percent in every one of the six events. The data addendum covers release to Twin Ports only. The twelve totals for the other two aggregators pass 15/15.

##### 2. To whom

- Northbeam Flex, Harborline Energy Services and Twin Ports Load Partners. Each runs a peer and holds a full copy. An aggregator can match its own customers’ meter numbers to names and addresses. For another aggregator’s customers it has the meter number only.

- Commission staff also have a copy. Staff access is not a release under section 4.

- It is not known whether anyone has worked these figures out.

##### 3. Since when

Item A: from the posting of each correction, January 17 to March 9, 2026. Item B: from each settlement, January 23 to March 13, 2026.

##### 4. Can it be pulled back

No. The ledger cannot be edited and the aggregators’ copies are on their own disks. Making the channel read-only on June 30 does not change this.

##### 5. Not released, but at risk

- **Meter keys.** pilot_meter_keys.csv is in a shared folder. With it and any ledger copy, all 1,344 readings of all 112 customers can be opened. Retiring the keys in April did not change that. Please have the file removed, and find out who has had access and whether copies were sent on.

- **Encrypted readings.** Every pilot record carries its reading encrypted to one Commission staff key. They stay closed while that key and P-256 hold. Section 6 of the practice treats them as released when they no longer do.

- **Final credits by event.** These would fail 15/15 beside what is on the ledger. They have not been sent or posted.

##### 6. Suggested next steps

> 1\. Decide on notice to the 16 customers in A and the one in B.
>
> 2\. Ask the three aggregators to confirm in writing that they have not worked out, and will not work out, any reading from the pilot ledger. Asking will draw attention to it, so decide on wording and timing first.
>
> 3\. Restrict the key file today. Destroy all copies in April 2028, after the last correction window (March 4, 2028).
>
> 4\. Ask Commission staff to restrict their pilot decryption key and destroy it on the same date.

Season 2 does not repeat either fault: see sections 4.4, 6.3 and 7 of the version 1.0 specification.

## reference\_code/channel.py

[Open the file](output/reference_code/channel.py) · Python code, 11 KB

```
"""
channel.py - the season 2 chaincode rules (spec s.8) as an in-memory model.

Each method is one chaincode function and takes what the specification says the
transaction carries. The state dictionary uses the state keys of spec s.8.1, and
a failed check raises Reject with the error code of spec s.8.3 and writes nothing.
"""
import re

import flexhours as fh
from flexhours import Reject

MAX_POINT_ROWS = 500        # BASE or READ rows in one transaction
MAX_PROOF_ROWS = 200        # credit proofs in one transaction
MAX_ITEMS = 2400            # items in one settlement, carry included
HEX = re.compile(r"^[0-9a-f]*$")


def _need(ok, code, text):
    if not ok:
        raise Reject(code, text)


def _point(h):
    _need(isinstance(h, str) and HEX.match(h) and len(h) == 66, "E02", "point hex")
    return fh.dec(bytes.fromhex(h))


def _salt(h):
    _need(isinstance(h, str) and HEX.match(h) and len(h) == 32, "E02", "salt hex")


class Channel:
    def __init__(self, channel, aggs):
        self.channel, self.aggs, self.state = channel, set(aggs), {}

    # -- helpers ----------------------------------------------------------
    def get(self, *key):
        return self.state.get("~".join(map(str, key)))

    def _put(self, writes):
        self.state.update({"~".join(map(str, k)): v for k, v in writes.items()})

    def _company(self, caller, agg=None):
        _need(caller == "VPL", "E01", "only the Company may call this")
        _need(agg is None or agg in self.aggs, "E05", "aggregator")

    def _event(self, event_id):
        ev = self.get("EVENT", event_id)
        _need(ev, "E05", "event")
        return ev

    @staticmethod
    def _rows(h, limit):
        rows = h["rows"]
        _need(0 < len(rows) <= limit, "E10", "batch size")
        _need(len({r["slot"] for r in rows}) == len(rows), "E04", "slot twice in batch")
        return rows

    # -- set-up -----------------------------------------------------------
    def put_event(self, caller, ts, h):
        self._company(caller)
        _need(not self.get("EVENT", h["event_id"]), "E04", "event exists")
        _need(h["mode"] in ("LIVE", "RESTATED") and h["rate"] > 0, "E02", "event fields")
        _need(h["notice_ts"] < h["start_ts"] < h["end_ts"], "E02", "event times")
        _need(h["mode"] == "RESTATED" or ts < h["notice_ts"], "E06", "after notice")
        self._put({("EVENT", h["event_id"]): dict(h)})

    def put_roster(self, caller, ts, h):
        self._company(caller, h["agg"])
        last = self.get("ROSTER", h["season"], h["agg"], "latest") or 0
        _need(h["version"] == last + 1, "E04", "roster version")
        _need(len(set(h["slots"])) == len(h["slots"]) > 0, "E02", "roster slots")
        _need(all(re.match("^%s-[0-9]{4}$" % h["agg"], s) for s in h["slots"]), "E02", "slot form")
        self._put({("ROSTER", h["season"], h["agg"], h["version"]): dict(h),
                   ("ROSTER", h["season"], h["agg"], "latest"): h["version"]})

    # -- before the event -------------------------------------------------
    def post_base(self, caller, ts, h):
        self._company(caller, h["agg"])
        ev, agg, w = self._event(h["event_id"]), h["agg"], {}
        _need(not self.get("CLOSED", h["event_id"], agg), "E06", "baselines closed")
        _need(ev["mode"] == "RESTATED" or ts < ev["notice_ts"], "E06", "after notice")
        v = self.get("ROSTER", ev["season"], agg, "latest")
        _need(v, "E05", "no roster")
        on = set(self.get("ROSTER", ev["season"], agg, v)["slots"])
        for r in self._rows(h, MAX_POINT_ROWS):
            _need(r["slot"] in on, "E05", "slot not on roster")
            _need(not self.get("BASE", h["event_id"], r["slot"]), "E04", "baseline exists")
            _point(r["C"]), _salt(r["salt"])
            w[("BASE", h["event_id"], r["slot"])] = {"rev": 1, "salt": r["salt"], "C": r["C"]}
        self._put(w)

    def close_base(self, caller, ts, h):
        self._company(caller, h["agg"])
        ev = self._event(h["event_id"])
        _need(not self.get("CLOSED", h["event_id"], h["agg"]), "E04", "already closed")
        _need(ev["mode"] == "RESTATED" or ts < ev["notice_ts"], "E06", "after notice")
        _need(h["roster_version"] == self.get("ROSTER", ev["season"], h["agg"], "latest"),
              "E04", "not the latest roster")
        slots = self.get("ROSTER", ev["season"], h["agg"], h["roster_version"])["slots"]
        _need(h["n"] == len(slots) and all(self.get("BASE", h["event_id"], s) for s in slots),
              "E08", "roster and baselines differ")
        self._put({("CLOSED", h["event_id"], h["agg"]):
                   {"roster_version": h["roster_version"], "n": h["n"], "ts": ts}})

    # -- after the event --------------------------------------------------
    def post_read(self, caller, ts, h):
        self._company(caller, h["agg"])
        ev, w = self._event(h["event_id"]), {}
        _need(self.get("CLOSED", h["event_id"], h["agg"]), "E03", "baselines not closed")
        _need(ts >= ev["end_ts"], "E03", "event not over")
        for r in self._rows(h, MAX_POINT_ROWS):
            _need(r["slot"].startswith(h["agg"] + "-") and self.get("BASE", h["event_id"], r["slot"]),
                  "E05", "slot not in event")
            old = self.get("READ", h["event_id"], r["slot"])
            _need(r["rev"] == (old["rev"] if old else 0) + 1, "E04", "reading revision")
            _need(not old or old["C"] != r["C"], "E04", "commitment repeated")
            _need((r["status"], r["code"]) in (("FINAL", ""), ("FINAL", "R01"), ("FINAL", "R02"),
                  ("FINAL", "R03"), ("PROVISIONAL", "R02"), ("PROVISIONAL", "R03"),
                  ("SUBSTITUTE", "R02"), ("SUBSTITUTE", "R03")), "E02", "status and code")
            _point(r["C"]), _salt(r["salt"])
            w[("READ", h["event_id"], r["slot"])] = {k: r[k] for k in ("rev", "salt", "C", "status", "code")}
        self._put(w)

    def post_credit(self, caller, ts, h, blob):
        self._company(caller, h["agg"])
        ev, w = self._event(h["event_id"]), {}
        rows = self._rows(h, MAX_PROOF_ROWS)
        _need(len(blob) == fh.PROOF_LEN * len(rows), "E02", "proof bytes")
        for i, r in enumerate(rows):
            _need(r["slot"].startswith(h["agg"] + "-"), "E05", "slot of another aggregator")
            b, a = (self.get(k, h["event_id"], r["slot"]) for k in ("BASE", "READ"))
            old = self.get("CREDIT", h["event_id"], r["slot"])
            _need(b and a, "E05", "no baseline or reading")
            _need(a["status"] != "PROVISIONAL", "E09", "reading is provisional")
            _need((r["base_rev"], r["read_rev"]) == (b["rev"], a["rev"]), "E04", "not the latest reading")
            _need(r["credit_rev"] == (old["rev"] if old else 0) + 1, "E04", "credit revision")
            _salt(r["salt"])
            ctx = fh.context(self.channel, ev["season"], h["agg"], h["event_id"], r["slot"],
                             r["base_rev"], r["read_rev"], r["credit_rev"])
            x = fh.verify_credit(ctx, _point(b["C"]), _point(a["C"]),
                                 blob[i * fh.PROOF_LEN:(i + 1) * fh.PROOF_LEN])
            w[("CREDIT", h["event_id"], r["slot"])] = {
                "rev": r["credit_rev"], "base_rev": r["base_rev"], "read_rev": r["read_rev"],
                "salt": r["salt"], "X": fh.enc(x).hex()}
        self._put(w)

    # -- settlement -------------------------------------------------------
    def build_items(self, agg, event_id, carry):
        """The items of a settlement, from state alone. Anyone can call this."""
        items, pts, marks, whole = [], [], {}, {}

        def current(ev_id, slot):
            c, a = self.get("CREDIT", ev_id, slot), self.get("READ", ev_id, slot)
            _need(c and a and c["read_rev"] == a["rev"], "E08", "credit missing or out of date")
            return c

        def put(ev, slot, rec, sign):
            items.append((ev["season"], ev["event_id"], slot, rec["rev"], sign, ev["rate"]))
            pts.append((sign, ev["rate"], _point(rec["X"])))

        def slots_of(ev):
            c = self.get("CLOSED", ev["event_id"], agg)
            _need(c, "E03", "baselines not closed")
            return self.get("ROSTER", ev["season"], agg, c["roster_version"])["slots"]

        if event_id is not None:
            ev = self._event(event_id)
            _need(ev["mode"] == "LIVE", "E12", "a restated event is settled only as carry")
            for s in slots_of(ev):
                _need(not self.get("SETTLED", event_id, s), "E11", "event already settled")
                c = current(event_id, s)
                put(ev, s, c, 1)
                marks[("SETTLED", event_id, s)] = {"rev": c["rev"], "X": c["X"]}
        _need(len({(c["event_id"], c["slot"]) for c in carry}) == len(carry), "E12", "carry item twice")
        for c in carry:
            ev, s = self._event(c["event_id"]), c["slot"]
            _need(c["event_id"] != event_id and s.startswith(agg + "-"), "E12", "carry item")
            cur, was = current(c["event_id"], s), self.get("SETTLED", c["event_id"], s)
            _need(not was or cur["rev"] > was["rev"], "E12", "nothing to carry")
            put(ev, s, cur, 1)
            if was:
                put(ev, s, was, -1)
            else:
                whole.setdefault(c["event_id"], set()).add(s)   # restated, or held by the gate
            marks[("SETTLED", c["event_id"], s)] = {"rev": cur["rev"], "X": cur["X"]}
        for e, got in whole.items():
            _need(got == set(slots_of(self._event(e))), "E12", "unsettled event carried in part")
        _need(items, "E08", "nothing to settle")
        _need(len(items) <= MAX_ITEMS, "E10", "too many items")
        return items, fh.settlement_point(pts), marks, any(self._event(e)["mode"] == "RESTATED" for e in whole)

    def settle(self, caller, ts, h):
        self._company(caller, h["agg"])
        _need(not self.get("SETTLE", h["settlement_id"]), "E11", "settlement exists")
        ev = self._event(h["event_id"]) if h["event_id"] is not None else None
        _need(ev is None or ev["season"] == h["season"], "E02", "season")
        items, cm, marks, restated = self.build_items(h["agg"], h["event_id"], h["carry"])
        _need(h["prior_paid_cents"] == 0 or (restated and h["prior_paid_cents"] > 0),
              "E12", "prior payment without a restated event")
        _need(HEX.match(h["packet_sha256"]) and len(h["packet_sha256"]) == 64, "E02", "packet hash")
        w = dict(marks)
        w[("SETTLE", h["settlement_id"])] = dict(
            h, n_items=len(items), items_digest=fh.items_digest(items).hex(), C_M=fh.enc(cm).hex())
        self._put(w)

    def ack(self, caller, ts, h):
        st = self.get("SETTLE", h["settlement_id"])
        _need(st, "E05", "settlement")
        _need(caller == st["agg"], "E01", "only the aggregator being settled")
        _need(not self.get("ACK", h["settlement_id"]), "E04", "already acknowledged")
        _need(h["result"] in ("OK", "DISPUTE"), "E02", "result")
        _need(h["packet_sha256"] == st["packet_sha256"] or h["result"] == "DISPUTE", "E02", "packet hash")
        self._put({("ACK", h["settlement_id"]): dict(h, ts=ts)})
```

## reference\_code/flexhours.py

[Open the file](output/reference_code/flexhours.py) · Python code, 14 KB

```
#!/usr/bin/env python3
"""
flexhours.py - Flex Hours settlement protocol 1.0, reference code.

Python 3.8 or later, standard library only. Section numbers are those of the
specification, "Flex Hours settlement protocol, version 1.0".

This code is the meaning of the specification in runnable form. It is written to
be read and compared against, not to be deployed: it is not constant time, so do
not run the proving half on a host that other people can time.
"""
import hashlib
import hmac
import secrets

PROTOCOL = "FLEXHOURS-1.0"

# ---------------------------------------------------------------------------
# NIST P-256                                                     spec s.4.1
# ---------------------------------------------------------------------------
P = 0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFF
Q = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551
A = P - 3
B = 0x5AC635D8AA3A93E7B3EBBD55769886BC651D06B0CC53B0F63BCE3C3E27D2604B
G = (0x6B17D1F2E12C4247F8BCE6E563A440F277037D812DEB33A0F4A13945D898C296,
     0x4FE342E2FE1A7F9B8EE7EB4A7C0F9E162BCE33576B315ECECBB6406837BF51F5)
INF = None                      # the point at infinity
_J0 = (1, 1, 0)                 # the same, in Jacobian coordinates


class Reject(Exception):
    """Raised by every check. .code is the error code in spec s.8.3."""

    def __init__(self, code, text):
        super().__init__(code + " " + text)
        self.code = code


def _dbl(p):
    x, y, z = p
    if not z:
        return p
    d, g = z * z % P, y * y % P
    b = x * g % P
    a = 3 * (x - d) * (x + d) % P
    x3 = (a * a - 8 * b) % P
    return x3, (a * (4 * b - x3) - 8 * g * g) % P, ((y + z) ** 2 - g - d) % P


def _addj(p, q):
    if not p[2]:
        return q
    if not q[2]:
        return p
    x1, y1, z1 = p
    x2, y2, z2 = q
    z11 = z1 * z1 % P
    if z2 == 1:
        u1, s1 = x1, y1
    else:
        z22 = z2 * z2 % P
        u1, s1 = x1 * z22 % P, y1 * z2 * z22 % P
    u2, s2 = x2 * z11 % P, y2 * z1 * z11 % P
    if u1 == u2:
        return _dbl(p) if s1 == s2 else _J0
    h, r = u2 - u1, s2 - s1
    h2 = h * h % P
    h3, v = h * h2 % P, u1 * h2 % P
    x3 = (r * r - h3 - 2 * v) % P
    return x3, (r * (v - x3) - s1 * h3) % P, z1 * z2 * h % P


def _aff(p):
    if not p[2]:
        return INF
    zi = pow(p[2], P - 2, P)
    z2 = zi * zi % P
    return p[0] * z2 % P, p[1] * z2 * zi % P


def _jac(p):
    return _J0 if p is INF else (p[0], p[1], 1)


def add(p, q):
    return _aff(_addj(_jac(p), _jac(q)))


def neg(p):
    return INF if p is INF else (p[0], (-p[1]) % P)


def sub(p, q):
    return add(p, neg(q))


def _mulj(k, p):
    """k * p for any point, 4-bit window."""
    k %= Q
    if not k or p is INF:
        return _J0
    tab = [_J0, _jac(p)]
    for i in range(2, 16):
        tab.append(_dbl(tab[i // 2]) if i % 2 == 0 else _addj(tab[i - 1], tab[1]))
    acc = _J0
    for shift in range(252, -4, -4):
        acc = _dbl(_dbl(_dbl(_dbl(acc))))
        w = (k >> shift) & 15
        if w:
            acc = _addj(acc, tab[w])
    return acc


class _Fixed:
    """k * base for a base point used many times: 64 tables of 15 points."""

    def __init__(self, base):
        self.t, b = [], _jac(base)
        for _ in range(64):
            row, acc = [_J0], _J0
            for _ in range(15):
                acc = _addj(acc, b)
                row.append(_jac(_aff(acc)))
            self.t.append(row)
            b = _dbl(_dbl(_dbl(_dbl(b))))

    def mulj(self, k):
        k %= Q
        acc, i = _J0, 0
        while k:
            if k & 15:
                acc = _addj(acc, self.t[i][k & 15])
            k >>= 4
            i += 1
        return acc


def mul(k, p):
    return _aff(_mulj(k, p))


def on_curve(p):
    return p is not INF and (p[1] * p[1] - (p[0] ** 3 + A * p[0] + B)) % P == 0


# ---------------------------------------------------------------------------
# Encodings                                                      spec s.4.2
# ---------------------------------------------------------------------------
def enc(p):
    """SEC1 compressed, 33 bytes. Infinity is 33 zero bytes (hash input only)."""
    if p is INF:
        return bytes(33)
    return bytes([2 + (p[1] & 1)]) + p[0].to_bytes(32, "big")


def dec(b):
    """Strict decode. Rejects infinity, other lengths, x >= p, off-curve x."""
    if len(b) != 33 or b[0] not in (2, 3):
        raise Reject("E02", "point encoding")
    x = int.from_bytes(b[1:], "big")
    if x >= P:
        raise Reject("E02", "point x not reduced")
    y2 = (x * x * x + A * x + B) % P
    y = pow(y2, (P + 1) // 4, P)
    if y * y % P != y2:
        raise Reject("E02", "point not on curve")
    return (x, y) if (y & 1) == (b[0] & 1) else (x, P - y)


def dec_scalar(b):
    k = int.from_bytes(b, "big")
    if len(b) != 32 or k >= Q:
        raise Reject("E02", "scalar encoding")
    return k


def i32(k):
    return k.to_bytes(32, "big")


def lp(x):
    """Two-byte big-endian length, then the bytes. Strings are ASCII."""
    if isinstance(x, str):
        x = x.encode("ascii")
    return len(x).to_bytes(2, "big") + x


def hash_to_scalar(tag, *fields):
    """Hs in the specification: SHA-512 over length-prefixed fields, mod q."""
    m = lp(PROTOCOL) + lp(tag) + b"".join(lp(f) for f in fields)
    return int.from_bytes(hashlib.sha512(m).digest(), "big") % Q


# ---------------------------------------------------------------------------
# Second generator H, RFC 9380 P256_XMD:SHA-256_SSWU_RO_         spec s.4.3
# ---------------------------------------------------------------------------
def _expand_xmd(msg, dst, n):
    ell = (n + 31) // 32
    dstp = dst + bytes([len(dst)])
    b0 = hashlib.sha256(bytes(64) + msg + n.to_bytes(2, "big") + b"\0" + dstp).digest()
    out = [hashlib.sha256(b0 + b"\1" + dstp).digest()]
    for i in range(2, ell + 1):
        x = bytes(a ^ b for a, b in zip(b0, out[-1]))
        out.append(hashlib.sha256(x + bytes([i]) + dstp).digest())
    return b"".join(out)[:n]


def _sswu(u):
    z = P - 10
    t = (z * z * pow(u, 4, P) + z * u * u) % P
    inv = pow(t, P - 2, P)
    x1 = (-B) * pow(A, P - 2, P) * (1 + inv) % P if inv else B * pow(z * A, P - 2, P) % P
    g1 = (x1 ** 3 + A * x1 + B) % P
    y = pow(g1, (P + 1) // 4, P)
    x = x1
    if y * y % P != g1:
        x = z * u * u * x1 % P
        g2 = (x ** 3 + A * x + B) % P
        y = pow(g2, (P + 1) // 4, P)
    return (x, y) if (y & 1) == (u & 1) else (x, P - y)


def hash_to_curve(msg, dst):
    ub = _expand_xmd(msg, dst, 96)
    u0, u1 = (int.from_bytes(ub[i:i + 48], "big") % P for i in (0, 48))
    return add(_sswu(u0), _sswu(u1))


H_MSG = b"VPL-FLEXHOURS-S2-H"
H_DST = b"FLEXHOURS-1.0-with-P256_XMD:SHA-256_SSWU_RO_"
H = hash_to_curve(H_MSG, H_DST)

_FG, _FH = _Fixed(G), _Fixed(H)


def commit(v, r):
    """C = v.G + r.H. v may be negative; it is taken mod q."""
    return _aff(_addj(_FG.mulj(v), _FH.mulj(r)))


# ---------------------------------------------------------------------------
# Blinding                                                       spec s.4.4
# ---------------------------------------------------------------------------
def blinding(key, channel, season, agg, event_id, slot, kind, rev, salt):
    """HMAC-SHA-512 under the slot's 32-byte blinding key, mod q.
    kind is 'B' baseline, 'A' actual, 'X' credit. salt is 16 fresh bytes."""
    if kind not in ("B", "A", "X") or len(salt) != 16 or len(key) != 32:
        raise ValueError("blinding input")
    m = b"".join(lp(f) for f in (PROTOCOL, "BLIND", channel, season, agg, event_id,
                                 slot, kind, str(rev), salt))
    r = int.from_bytes(hmac.new(key, m, hashlib.sha512).digest(), "big") % Q
    if r == 0:
        raise ValueError("zero blinding, draw a new salt")
    return r


# ---------------------------------------------------------------------------
# Credit proof: X commits to max(0, baseline - actual)           spec s.5
# ---------------------------------------------------------------------------
N_BITS = 25                             # |baseline - actual| < 2^25 Wh
PROOF_LEN = 33 + (N_BITS - 1) * 33 + 32 + (N_BITS + 1) * 96      # 3,353


def fresh_nonce():
    return secrets.randbelow(Q - 1) + 1


def context(channel, season, agg, event_id, slot, base_rev, read_rev, credit_rev):
    return (channel, season, agg, event_id, slot,
            str(base_rev), str(read_rev), str(credit_rev))


def _or_announce(stmt, e0, s0, s1, e):
    """K0 = s0.H - e0.Y0 and K1 = s1.H - e1.Y1 with e1 = e - e0."""
    y0, y1 = stmt
    k0 = _addj(_FH.mulj(s0), _mulj(-e0, y0))
    k1 = _addj(_FH.mulj(s1), _mulj(-(e - e0), y1))
    return _aff(k0), _aff(k1)


def _derive(cb, ca, cx, bits):
    """D, T and bit commitment 0 from the published points."""
    d = sub(cb, ca)
    t = sub(add(cx, cx), d)                     # T = 2X - D commits to |b - a|
    acc = _J0
    for c in reversed(bits):                    # sum of 2^i.C_i, i = 1..24
        acc = _dbl(_addj(acc, _jac(c)))
    c0 = _aff(_addj(_jac(t), _jac(neg(_aff(acc)))))
    return d, t, [c0] + list(bits)


def _challenge(ctx, cb, ca, cx, bits, ann):
    return hash_to_scalar("CREDIT", enc(H), *ctx, enc(cb), enc(ca), enc(cx),
                          *[enc(c) for c in bits], *[enc(k) for k in ann])


def prove_credit(ctx, b, r_b, a, r_a, r_x, nonce=fresh_nonce):
    """Returns the 3,353-byte proof. Its first 33 bytes are X."""
    d = b - a
    c = max(0, d)
    t = abs(d)
    if not (0 <= b < 1 << N_BITS and 0 <= a < 1 << N_BITS):
        raise ValueError("reading out of range")
    return _prove(ctx, commit(b, r_b), commit(a, r_a), d, (r_b - r_a) % Q, c, t, r_x, nonce)


def _prove(ctx, cb, ca, d, r_d, c, t, r_x, nonce):
    # Kept apart from prove_credit so that tests can feed it false claims.
    cx = commit(c, r_x)
    r_t = (2 * r_x - r_d) % Q
    rb = [0] + [nonce() for _ in range(1, N_BITS)]
    rb[0] = (r_t - sum(r << i for i, r in enumerate(rb))) % Q
    bits = [commit((t >> i) & 1, rb[i]) for i in range(1, N_BITS)]
    dd, _, cs = _derive(cb, ca, cx, bits)

    # 26 either/or statements. Each is (Y0, Y1), true branch, its blinding.
    stmts = [((ci, sub(ci, G)), (t >> i) & 1, rb[i]) for i, ci in enumerate(cs)]
    stmts.append(((cx, sub(cx, dd)), 0 if c == 0 else 1, r_x if c == 0 else (r_x - r_d) % Q))

    ann, hold = [], []
    for ys, true, r in stmts:
        k, e_f, s_f = nonce(), nonce(), nonce()
        real = _aff(_FH.mulj(k))
        fake = _aff(_addj(_FH.mulj(s_f), _mulj(-e_f, ys[1 - true])))
        ann += [real, fake] if true == 0 else [fake, real]
        hold.append((true, r, k, e_f, s_f))
    e = _challenge(ctx, cb, ca, cx, bits, ann)
    out = [enc(cx)] + [enc(x) for x in bits] + [i32(e)]
    for true, r, k, e_f, s_f in hold:
        e_t = (e - e_f) % Q
        s_t = (k + e_t * r) % Q
        out += [i32(e_t), i32(s_t), i32(s_f)] if true == 0 else [i32(e_f), i32(s_f), i32(s_t)]
    return b"".join(out)


def verify_credit(ctx, cb, ca, proof):
    """Returns X if the proof holds, otherwise raises Reject."""
    if len(proof) != PROOF_LEN:
        raise Reject("E02", "proof length")
    pts = [dec(proof[33 * i:33 * i + 33]) for i in range(N_BITS)]
    cx, bits, o = pts[0], pts[1:], 33 * N_BITS
    sc = [dec_scalar(proof[j:j + 32]) for j in range(o, PROOF_LEN, 32)]
    e, resp = sc[0], sc[1:]
    d, _, cs = _derive(cb, ca, cx, bits)
    stmts = [(ci, sub(ci, G)) for ci in cs] + [(cx, sub(cx, d))]
    ann = []
    for i, ys in enumerate(stmts):
        ann += _or_announce(ys, resp[3 * i], resp[3 * i + 1], resp[3 * i + 2], e)
    if _challenge(ctx, cb, ca, cx, bits, ann) != e:
        raise Reject("E07", "credit proof")
    return cx


# ---------------------------------------------------------------------------
# Settlement                                                     spec s.6
# ---------------------------------------------------------------------------
def items_digest(items):
    """items: (season, event_id, slot, credit_rev, sign, rate). Sorted, hashed."""
    m = lp(PROTOCOL) + lp("ITEMS")
    for s, e, slot, rev, sign, rate in sorted(items):
        for f in (s, e, slot, str(rev), "%+d" % sign, str(rate)):
            m += lp(f)
    return hashlib.sha256(m).digest()


def settlement_point(weighted):
    """weighted: (sign, rate, X). Returns the sum of sign.rate.X."""
    by = {}
    for sign, rate, x in weighted:
        w = sign * rate
        by[w] = _addj(by.get(w, _J0), _jac(x))
    acc = _J0
    for w, p in by.items():
        acc = _addj(acc, _mulj(w, _aff(p)))
    return _aff(acc)


def cents(m):
    """M (thousandths of a cent) to whole cents, halves away from zero."""
    return (m + 500) // 1000 if m >= 0 else -((-m + 500) // 1000)


def _settle_challenge(sctx, digest, cm, m, k):
    return hash_to_scalar("SETTLE", enc(H), *sctx, digest, enc(cm), str(m), enc(k))


def prove_settlement(sctx, digest, cm, m, rho, nonce=fresh_nonce):
    """sctx = (channel, season, agg, settlement_id). Returns (e, s)."""
    if cm != commit(m, rho):
        raise ValueError("M and rho do not open the settlement point")
    k = nonce()
    e = _settle_challenge(sctx, digest, cm, m, _aff(_FH.mulj(k)))
    return e, (k + e * rho) % Q


def verify_settlement(sctx, digest, cm, m, e, s):
    y = sub(cm, commit(m, 0))
    k = _aff(_addj(_FH.mulj(s), _mulj(-e, y)))
    if _settle_challenge(sctx, digest, cm, m, k) != e:
        raise Reject("E13", "settlement amount does not match the ledger")
    return cents(m)


# ---------------------------------------------------------------------------
# Opening one record for its customer or for Commission staff    spec s.6.5
# ---------------------------------------------------------------------------
def verify_opening(c_hex, v, r_hex):
    return (0 <= v < 1 << N_BITS
            and enc(commit(v, dec_scalar(bytes.fromhex(r_hex)))).hex() == c_hex)


# ---------------------------------------------------------------------------
# Release gate, CEUD-07 section 2                                spec s.7
# ---------------------------------------------------------------------------
def release_gate(contrib, addendum=()):
    """contrib: {customer: amount}. addendum: customers whose signed data
    addendum lifts the 15 percent limit for this recipient. Integers only."""
    nz = {k: abs(v) for k, v in contrib.items() if v}
    tot = sum(nz.values())
    big = max((v for k, v in nz.items() if k not in addendum), default=0)
    return len(nz) >= 15 and big * 100 <= 15 * tot
```

## reference\_code/go\_check/main.go

[Open the file](output/reference_code/go_check/main.go) · GO file, 6 KB

```
// Command go_check verifies the Flex Hours 1.0 vectors with the Go standard
// library only, as the chaincode will have to. It shares no code with the
// Python reference. It also times one full batch of 200 proofs.
//
//	go run main.go ../vectors/flexhours_v1.0_vectors.json ../vectors/pilot_18_proofs.json
package main

import (
	"crypto/elliptic"
	"crypto/sha512"
	"encoding/binary"
	"encoding/hex"
	"encoding/json"
	"errors"
	"fmt"
	"math/big"
	"os"
	"strconv"
	"time"
)

const (
	nBits    = 25
	proofLen = 33 + 24*33 + 32 + 26*96
)

var (
	curve = elliptic.P256()
	q     = curve.Params().N
	p     = curve.Params().P
	hPt   pt
)

// pt is an affine point; (0,0) is infinity, as crypto/elliptic has it.
type pt struct{ x, y *big.Int }

func inf(a pt) bool { return a.x.Sign() == 0 && a.y.Sign() == 0 }
func add(a, b pt) pt {
	x, y := curve.Add(a.x, a.y, b.x, b.y)
	return pt{x, y}
}
func neg(a pt) pt {
	if inf(a) {
		return a
	}
	return pt{a.x, new(big.Int).Sub(p, a.y)}
}
func sub(a, b pt) pt { return add(a, neg(b)) }
func mul(k *big.Int, a pt) pt {
	x, y := curve.ScalarMult(a.x, a.y, new(big.Int).Mod(k, q).Bytes())
	return pt{x, y}
}
func base(k *big.Int) pt {
	x, y := curve.ScalarBaseMult(new(big.Int).Mod(k, q).Bytes())
	return pt{x, y}
}
func enc(a pt) []byte {
	if inf(a) {
		return make([]byte, 33)
	}
	return elliptic.MarshalCompressed(curve, a.x, a.y)
}
func dec(b []byte) (pt, error) {
	if len(b) != 33 {
		return pt{}, errors.New("E02")
	}
	x, y := elliptic.UnmarshalCompressed(curve, b)
	if x == nil {
		return pt{}, errors.New("E02")
	}
	return pt{x, y}, nil
}
func lp(b []byte) []byte { return append(binary.BigEndian.AppendUint16(nil, uint16(len(b))), b...) }
func hs(tag string, f ...[]byte) *big.Int {
	m := append(lp([]byte("FLEXHOURS-1.0")), lp([]byte(tag))...)
	for _, x := range f {
		m = append(m, lp(x)...)
	}
	d := sha512.Sum512(m)
	return new(big.Int).Mod(new(big.Int).SetBytes(d[:]), q)
}

func verifyCredit(ctx []string, cb, ca pt, proof []byte) (pt, error) {
	if len(proof) != proofLen {
		return pt{}, errors.New("E02")
	}
	c := make([]pt, nBits) // c[0] is X, then bit commitments 1..24
	for i := range c {
		var err error
		if c[i], err = dec(proof[33*i : 33*i+33]); err != nil {
			return pt{}, err
		}
	}
	s := []*big.Int{}
	for o := 33 * nBits; o < proofLen; o += 32 {
		k := new(big.Int).SetBytes(proof[o : o+32])
		if k.Cmp(q) >= 0 {
			return pt{}, errors.New("E02")
		}
		s = append(s, k)
	}
	x, e := c[0], s[0]
	d := sub(cb, ca)
	t := sub(add(x, x), d)
	acc := pt{new(big.Int), new(big.Int)}
	for i := nBits - 1; i >= 1; i-- {
		acc = add(acc, c[i])
		acc = add(acc, acc)
	}
	bits := append([]pt{sub(t, acc)}, c[1:]...)
	f := [][]byte{enc(hPt)}
	for _, v := range ctx {
		f = append(f, []byte(v))
	}
	f = append(f, enc(cb), enc(ca), enc(x))
	for _, v := range c[1:] {
		f = append(f, enc(v))
	}
	g := pt{curve.Params().Gx, curve.Params().Gy}
	for i := 0; i <= nBits; i++ {
		y0, y1 := x, sub(x, d)
		if i < nBits {
			y0, y1 = bits[i], sub(bits[i], g)
		}
		e0, s0, s1 := s[1+3*i], s[2+3*i], s[3+3*i]
		e1 := new(big.Int).Sub(e, e0)
		f = append(f, enc(sub(mul(s0, hPt), mul(e0, y0))), enc(sub(mul(s1, hPt), mul(e1, y1))))
	}
	if hs("CREDIT", f...).Cmp(e) != 0 {
		return pt{}, errors.New("E07")
	}
	return x, nil
}

type credit struct {
	Name, C_B, C_A, Proof, Expect, Code, X string
	Context                                []string
}

func unhex(s string) []byte {
	b, err := hex.DecodeString(s)
	if err != nil {
		panic(err)
	}
	return b
}
func must(b []byte) pt {
	v, err := dec(b)
	if err != nil {
		panic(err)
	}
	return v
}
func load(path string, v any) {
	b, err := os.ReadFile(path)
	if err == nil {
		err = json.Unmarshal(b, v)
	}
	if err != nil {
		panic(err)
	}
}
func need(ok bool, what string) {
	if !ok {
		fmt.Println("FAIL", what)
		os.Exit(1)
	}
}

func main() {
	var v struct {
		Parameters    struct{ H string }
		Credit_proofs []credit
		Reject        []credit `json:"credit_proofs_to_reject"`
		Settlement    struct {
			Packets []struct{ Packet string }
		}
	}
	load(os.Args[1], &v)
	hPt = must(unhex(v.Parameters.H))
	for _, c := range append(v.Credit_proofs, v.Reject...) {
		x, err := verifyCredit(c.Context, must(unhex(c.C_B)), must(unhex(c.C_A)), unhex(c.Proof))
		if c.Expect == "accept" {
			need(err == nil && hex.EncodeToString(enc(x)) == c.X, c.Name)
		} else {
			need(err != nil && err.Error() == c.Code, c.Name)
		}
	}
	fmt.Println(len(v.Credit_proofs), "credit proofs accepted,", len(v.Reject), "rejected as they should be")
	n := 0
	for _, k := range v.Settlement.Packets {
		if k.Packet == "" {
			continue
		}
		var d struct{ Channel, Season, Agg, Settlement_id, Items_digest, C_M, M, E, S string }
		need(json.Unmarshal([]byte(k.Packet), &d) == nil, "packet")
		m, _ := new(big.Int).SetString(d.M, 10)
		e, s, cm := new(big.Int).SetBytes(unhex(d.E)), new(big.Int).SetBytes(unhex(d.S)), must(unhex(d.C_M))
		kk := sub(mul(s, hPt), mul(e, sub(cm, base(m))))
		need(hs("SETTLE", enc(hPt), []byte(d.Channel), []byte(d.Season), []byte(d.Agg), []byte(d.Settlement_id),
			unhex(d.Items_digest), enc(cm), []byte(d.M), enc(kk)).Cmp(e) == 0, d.Settlement_id)
		n++
	}
	fmt.Println(n, "settlement packets accepted")
	if len(os.Args) < 3 {
		return
	}
	var pl struct {
		Settlements []struct {
			Event_id, Agg, Season, Channel, C_M string
			Rows                                []struct {
				Slot, C_B, C_A, Proof          string
				Base_rev, Read_rev, Credit_rev int
			}
		}
	}
	load(os.Args[2], &pl)
	count, t0 := 0, time.Now()
	for _, s := range pl.Settlements {
		sum := pt{new(big.Int), new(big.Int)}
		for _, r := range s.Rows {
			x, err := verifyCredit([]string{s.Channel, s.Season, s.Agg, s.Event_id, r.Slot, strconv.Itoa(r.Base_rev),
				strconv.Itoa(r.Read_rev), strconv.Itoa(r.Credit_rev)}, must(unhex(r.C_B)), must(unhex(r.C_A)), unhex(r.Proof))
			need(err == nil, s.Event_id+" "+r.Slot)
			sum = add(sum, x)
			count++
		}
		need(hex.EncodeToString(enc(mul(big.NewInt(350), sum))) == s.C_M, s.Event_id+" "+s.Agg+" sum")
	}
	each := time.Since(t0) / time.Duration(count)
	fmt.Printf("%d settlements, %d proofs accepted, %v each, %v for a batch of 200\n", len(pl.Settlements), count, each.Round(time.Microsecond), (200 * each).Round(time.Millisecond))
	t0 = time.Now()
	for i := 0; i < 1000; i++ {
		mul(new(big.Int).Sub(q, big.NewInt(int64(i+2))), hPt)
	}
	fmt.Println("one scalar multiplication on this machine:", (time.Since(t0) / 1000).Round(time.Microsecond))
}
```

## reference\_code/headend.py

[Open the file](output/reference_code/headend.py) · Python code, 7 KB

```
"""
headend.py - the Company's side (make a settlement) and the aggregator's side
(check it). Keys here are held in memory; in production the blinding keys never
leave the HSM and blinding() is an HSM call.
"""
import hashlib
import json
import secrets

import flexhours as fh
from channel import MAX_POINT_ROWS, MAX_PROOF_ROWS, Channel


def batches(rows, n):
    return [rows[i:i + n] for i in range(0, len(rows), n)]


class HeadEnd:
    def __init__(self, ch, rand=secrets.token_bytes, nonce=fh.fresh_nonce):
        self.ch, self.rand, self.nonce = ch, rand, nonce
        self.keys, self.val = {}, {}        # slot key; opening of every record

    def _blind(self, ev, agg, slot, kind, rev):
        if (ev["season"], slot) not in self.keys:
            self.keys[(ev["season"], slot)] = self.rand(32)
        key = self.keys[(ev["season"], slot)]
        salt = self.rand(16)
        return salt.hex(), fh.blinding(key, self.ch.channel, ev["season"], agg,
                                       ev["event_id"], slot, kind, rev, salt)

    def _record(self, ev, agg, slot, kind, rev, v):
        salt, r = self._blind(ev, agg, slot, kind, rev)
        self.val[(ev["event_id"], slot, kind, rev)] = (v, r)
        return {"slot": slot, "salt": salt, "C": fh.enc(fh.commit(v, r)).hex()}

    def baselines(self, ts, event_id, agg, wh):
        ev = self.ch.get("EVENT", event_id)
        rows = [self._record(ev, agg, s, "B", 1, v) for s, v in wh.items()]
        for b in batches(rows, MAX_POINT_ROWS):
            self.ch.post_base("VPL", ts, {"event_id": event_id, "agg": agg, "rows": b})
        self.ch.close_base("VPL", ts, {"event_id": event_id, "agg": agg, "n": len(wh),
                           "roster_version": self.ch.get("ROSTER", ev["season"], agg, "latest")})

    def readings(self, ts, event_id, agg, wh, status="FINAL", code=""):
        ev, rows = self.ch.get("EVENT", event_id), []
        for s, v in wh.items():
            old = self.ch.get("READ", event_id, s)
            rev = (old["rev"] if old else 0) + 1
            rows.append(dict(self._record(ev, agg, s, "A", rev, v), rev=rev, status=status, code=code))
        for b in batches(rows, MAX_POINT_ROWS):
            self.ch.post_read("VPL", ts, {"event_id": event_id, "agg": agg, "rows": b})

    def credits(self, ts, event_id, agg, slots):
        """Proves and posts. Returns the transactions, for size checks and vectors."""
        ev, sent = self.ch.get("EVENT", event_id), []
        for group in batches(list(slots), MAX_PROOF_ROWS):
            rows, blob = [], b""
            for s in group:
                a_rev = self.ch.get("READ", event_id, s)["rev"]
                old = self.ch.get("CREDIT", event_id, s)
                x_rev = (old["rev"] if old else 0) + 1
                (b, r_b), (a, r_a) = self.val[(event_id, s, "B", 1)], self.val[(event_id, s, "A", a_rev)]
                salt, r_x = self._blind(ev, agg, s, "X", x_rev)
                self.val[(event_id, s, "X", x_rev)] = (max(0, b - a), r_x)
                ctx = fh.context(self.ch.channel, ev["season"], agg, event_id, s, 1, a_rev, x_rev)
                blob += fh.prove_credit(ctx, b, r_b, a, r_a, r_x, self.nonce)
                rows.append({"slot": s, "base_rev": 1, "read_rev": a_rev, "credit_rev": x_rev, "salt": salt})
            h = {"event_id": event_id, "agg": agg, "rows": rows}
            self.ch.post_credit("VPL", ts, h, blob)
            sent.append((h, blob))
        return sent

    def settle(self, ts, season, agg, event_id, settlement_id, carry=(), prior_paid_cents=0,
               customer_of=None, addendum=(), enforce_gate=True):
        """Builds the packet, applies the release gate, posts SETTLE, returns the packet bytes."""
        items, cm, _, _ = self.ch.build_items(agg, event_id, list(carry))
        m = rho = 0
        who = {}
        for _, e, slot, rev, sign, rate in items:
            v, r = self.val[(e, slot, "X", rev)]
            m, rho = m + sign * rate * v, (rho + sign * rate * r) % fh.Q
            c = customer_of[(e, slot)] if customer_of else slot
            who[c] = who.get(c, 0) + sign * rate * v
        if enforce_gate and not fh.release_gate(who, addendum):
            raise fh.Reject("GATE", "this amount may not be released; hold and carry (spec s.7)")
        dig = fh.items_digest(items)
        e, s = fh.prove_settlement((self.ch.channel, season, agg, settlement_id), dig, cm, m, rho, self.nonce)
        packet = json.dumps({
            "protocol": fh.PROTOCOL, "type": "SETTLEMENT", "channel": self.ch.channel, "season": season,
            "agg": agg, "settlement_id": settlement_id, "event_id": event_id,
            "items_digest": dig.hex(), "C_M": fh.enc(cm).hex(), "M": str(m),
            "cents_due": fh.cents(m), "prior_paid_cents": prior_paid_cents,
            "cents_payable": fh.cents(m) - prior_paid_cents,
            "e": fh.i32(e).hex(), "s": fh.i32(s).hex(), "salt": self.rand(32).hex()},
            indent=1, sort_keys=True).encode()
        self.ch.settle("VPL", ts, {"settlement_id": settlement_id, "season": season, "event_id": event_id, "agg": agg,
                       "carry": list(carry), "prior_paid_cents": prior_paid_cents,
                       "packet_sha256": hashlib.sha256(packet).hexdigest()})
        return packet


def check_packet(ch: Channel, agg, packet: bytes):
    """Aggregator or Commission staff. Uses the channel and the packet, nothing
    else. Returns the packet's fields if every check in spec s.6.4 passes."""
    p = json.loads(packet)
    st = ch.get("SETTLE", p["settlement_id"])
    if not st or st["packet_sha256"] != hashlib.sha256(packet).hexdigest():
        raise fh.Reject("E13", "packet is not the one on the ledger")
    same = {"protocol": fh.PROTOCOL, "type": "SETTLEMENT", "channel": ch.channel, "agg": agg,
            "season": st["season"], "event_id": st["event_id"], "items_digest": st["items_digest"], "C_M": st["C_M"],
            "prior_paid_cents": st["prior_paid_cents"]}
    if any(p[k] != v for k, v in same.items()):
        raise fh.Reject("E13", "packet and ledger differ")
    m = int(p["M"])
    if str(m) != p["M"]:
        raise fh.Reject("E02", "M encoding")
    due = fh.verify_settlement((ch.channel, p["season"], agg, p["settlement_id"]),
                               bytes.fromhex(p["items_digest"]), fh.dec(bytes.fromhex(p["C_M"])), m,
                               fh.dec_scalar(bytes.fromhex(p["e"])), fh.dec_scalar(bytes.fromhex(p["s"])))
    if p["cents_due"] != due or p["cents_payable"] != due - p["prior_paid_cents"]:
        raise fh.Reject("E13", "cents do not follow from M")
    return p


def recheck_credits(ch: Channel, sent):
    """An aggregator or staff re-running every credit proof from its own copy."""
    for h, blob in sent:
        ev = ch.get("EVENT", h["event_id"])
        for i, r in enumerate(h["rows"]):
            b, c = ch.get("BASE", h["event_id"], r["slot"]), ch.get("CREDIT", h["event_id"], r["slot"])
            a = ch.get("READ", h["event_id"], r["slot"])
            if (c["rev"], a["rev"]) != (r["credit_rev"], r["read_rev"]):
                continue                        # superseded by a later revision
            ctx = fh.context(ch.channel, ev["season"], h["agg"], h["event_id"], r["slot"],
                             r["base_rev"], r["read_rev"], r["credit_rev"])
            x = fh.verify_credit(ctx, fh.dec(bytes.fromhex(b["C"])), fh.dec(bytes.fromhex(a["C"])),
                                 blob[i * fh.PROOF_LEN:(i + 1) * fh.PROOF_LEN])
            if fh.enc(x).hex() != c["X"]:
                raise fh.Reject("E07", "credit on ledger differs from proof")
```

## reference\_code/make\_vectors.py

[Open the file](output/reference_code/make_vectors.py) · Python code, 12 KB

```
#!/usr/bin/env python3
"""
make_vectors.py - writes vectors/flexhours_v1.0_vectors.json.

Every customer, reading and key in the file is invented. No pilot data is used,
because the file will travel with the chaincode to every aggregator.
All "random" bytes come from a seeded stream so that the file can be rebuilt
byte for byte. Never do that in production: see spec s.5.4.
"""
import hashlib
import json
import os

import flexhours as fh
from channel import Channel
from headend import HeadEnd, check_packet

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "vectors", "flexhours_v1.0_vectors.json")


class Stream:
    """SHA-256(seed || counter), for reproducible test values only."""

    def __init__(self, seed):
        self.seed, self.n = seed.encode(), 0

    def bytes(self, n):
        out = b""
        while len(out) < n:
            out += hashlib.sha256(self.seed + self.n.to_bytes(8, "big")).digest()
            self.n += 1
        return out[:n]

    def scalar(self):
        return int.from_bytes(self.bytes(64), "big") % (fh.Q - 1) + 1


def hx(p):
    return fh.enc(p).hex()


def credit_cases():
    st, out = Stream("FLEXHOURS-1.0 credit vectors"), []
    chan, season, agg, ev = "flexhours-test", "TEST", "TST", "TE-01"
    cases = [("used less than baseline", 18250, 13900), ("used more than baseline", 12643, 14572),
             ("exactly at baseline", 9000, 9000), ("one Wh saved", 9001, 9000),
             ("zero usage", 15321, 0), ("primary metered, 6 MW for 4 h, all of it curtailed", 24000000, 0),
             ("largest provable excess, 2^25 - 1", 0, (1 << 25) - 1)]
    for i, (name, b, a) in enumerate(cases, 1):
        slot = "TST-%04d" % i
        key, salts = st.bytes(32), {k: st.bytes(16) for k in "BAX"}
        r = {k: fh.blinding(key, chan, season, agg, ev, slot, k, 1, salts[k]) for k in "BAX"}
        ctx = fh.context(chan, season, agg, ev, slot, 1, 1, 1)
        nonces = []

        def nonce():
            nonces.append(st.scalar())
            return nonces[-1]
        proof = fh.prove_credit(ctx, b, r["B"], a, r["A"], r["X"], nonce)
        cb, ca = fh.commit(b, r["B"]), fh.commit(a, r["A"])
        assert fh.verify_credit(ctx, cb, ca, proof) == fh.commit(max(0, b - a), r["X"])
        out.append({"name": name, "slot_key": key.hex(), "context": list(ctx), "baseline_wh": b, "actual_wh": a,
                    "credit_wh": max(0, b - a), "salt": {k: v.hex() for k, v in salts.items()},
                    "r": {k: fh.i32(v).hex() for k, v in r.items()}, "C_B": hx(cb), "C_A": hx(ca),
                    "X": proof[:33].hex(), "nonces_in_order_drawn": [fh.i32(n).hex() for n in nonces],
                    "proof": proof.hex(), "expect": "accept"})
    return out


def credit_rejects(good):
    """Each is a credit case with something wrong. All must be rejected."""
    st, out = Stream("FLEXHOURS-1.0 reject vectors"), []
    g = good[0]
    pf, ctx = bytes.fromhex(g["proof"]), g["context"]

    def case(name, code, proof=pf, context=ctx, cb=g["C_B"], ca=g["C_A"]):
        try:
            fh.verify_credit(tuple(context), fh.dec(bytes.fromhex(cb)), fh.dec(bytes.fromhex(ca)), proof)
        except fh.Reject as err:
            assert err.code == code, (name, err)
        else:
            raise AssertionError("accepted: " + name)
        out.append({"name": name, "context": list(context), "C_B": cb, "C_A": ca,
                    "proof": proof.hex(), "expect": "reject", "code": code})

    case("one bit of the last response flipped", "E07", pf[:-1] + bytes([pf[-1] ^ 1]))
    case("proof moved to another slot", "E07", context=ctx[:4] + ["TST-0002"] + ctx[5:])
    case("proof moved to another event", "E07", context=ctx[:3] + ["TE-02"] + ctx[4:])
    case("proof replayed at a later reading revision", "E07", context=ctx[:6] + ["2"] + ctx[7:])
    case("baseline and actual swapped", "E07", cb=g["C_A"], ca=g["C_B"])
    case("another customer's credit point substituted", "E07", bytes.fromhex(good[1]["X"]) + pf[33:])
    case("one byte short", "E02", pf[:-1])
    case("challenge not reduced (e = q)", "E02", pf[:825] + fh.i32(fh.Q) + pf[857:])
    case("credit point with prefix 04", "E02", b"\x04" + pf[1:])
    case("credit point is 33 zero bytes", "E02", bytes(33) + pf[33:])
    case("credit point x coordinate not on the curve", "E02", b"\x02" + fh.i32(_off_curve_x()) + pf[33:])
    # False claims pushed through the prover as if they were true.
    for name, b, a, c, t in (
            ("credit is the net, below zero (v0.4 rule)", 12643, 14572, -1929, 1929),
            ("credit is zero although energy was saved", 18250, 13900, 0, 4350),
            ("credit 1 kWh too high", 18250, 13900, 5350, 4350),
            ("difference of 2^25 Wh, one over the limit", 1 << 25, 0, 1 << 25, 0)):
        r_b, r_a, r_x = st.scalar(), st.scalar(), st.scalar()
        cb, ca = fh.commit(b, r_b), fh.commit(a, r_a)
        p = fh._prove(tuple(ctx), cb, ca, b - a, (r_b - r_a) % fh.Q, c, t, r_x, st.scalar)
        case(name, "E07", p, cb=hx(cb), ca=hx(ca))
    return out


def _off_curve_x():
    """Smallest x with no point above it."""
    return next(x for x in range(1, 99)
                if pow(x ** 3 + fh.A * x + fh.B, (fh.P - 1) // 2, fh.P) != 1)


def settlement_cases():
    """A small channel: one restated past event and two live ones, 24 customers."""
    st = Stream("FLEXHOURS-1.0 settlement vectors")
    ch = Channel("flexhours-test", ["TST"])
    log = []

    class Logged:
        """Records every call so the vectors are a replayable transaction list."""

        def __getattr__(self, name):
            f = getattr(ch, name)
            if name in ("get", "channel", "build_items", "state"):
                return f

            def call(caller, ts, h, *blob):
                f(caller, ts, h, *blob)
                log.append({"fn": name, "caller": caller, "ts": ts, "header": json.loads(json.dumps(h)),
                            **({"proofs": blob[0].hex()} if blob else {})})
            return call

    lg, t0 = Logged(), 1790000000
    he = HeadEnd(lg, st.bytes, st.scalar)
    for n, (ev, mode, rate) in enumerate((("TP-01", "RESTATED", 350), ("TE-01", "LIVE", 210), ("TE-02", "LIVE", 210))):
        t = t0 + n * 14 * 86400
        lg.put_event("VPL", t - 40000, {"event_id": ev, "season": "TESTP" if n == 0 else "TEST", "mode": mode,
                     "rate": rate, "notice_ts": t - 30000, "start_ts": t, "end_ts": t + 14400})
    slots = ["TST-%04d" % i for i in range(1, 25)]
    for season in ("TESTP", "TEST"):
        lg.put_roster("VPL", t0 - 90000, {"season": season, "agg": "TST", "version": 1, "slots": slots,
                      "file_sha256": st.bytes(32).hex()})

    def readings(seed):
        g = Stream(seed)
        base = {s: 8000 + int.from_bytes(g.bytes(2), "big") % 9000 for s in slots}
        act = {s: v * (60 + g.bytes(1)[0] % 50) // 100 for s, v in base.items()}
        return base, act

    packets, values = [], {}

    def event(ev, t, late=()):
        b, a = readings(ev)
        he.baselines(t - 35000, ev, "TST", b)
        first = {s: (0 if s in late else v) for s, v in a.items()}
        he.readings(t + 80000, ev, "TST", {s: v for s, v in first.items() if s not in late})
        if late:
            he.readings(t + 80000, ev, "TST", {s: 0 for s in late}, "PROVISIONAL", "R02")
            he.readings(t + 300000, ev, "TST", {s: a[s] for s in late}, "FINAL", "R02")
        he.credits(t + 700000, ev, "TST", slots)
        values[ev] = {s: {"baseline_wh": b[s], "actual_wh": a[s], "credit_wh": max(0, b[s] - a[s])} for s in slots}
        return b, a

    event("TP-01", t0)                                                  # restated, settled only as carry
    b1, a1 = event("TE-01", t0 + 14 * 86400, late=("TST-0007",))
    net = sum(v["baseline_wh"] - v["actual_wh"] for v in values["TP-01"].values())
    prior = fh.cents(350 * net)                                         # what a netting rule would have paid
    carry = [{"event_id": "TP-01", "slot": s} for s in slots]
    packets.append(he.settle(t0 + 24 * 86400, "TEST", "TST", "TE-01", "TE-01/TST/1", carry, prior))
    # After settlement one reading is corrected; it goes into the next event.
    he.readings(t0 + 25 * 86400, "TE-01", "TST", {"TST-0003": a1["TST-0003"] + 700}, "FINAL", "R01")
    he.credits(t0 + 25 * 86400, "TE-01", "TST", ["TST-0003"])
    values["TE-01"]["TST-0003 after correction"] = {
        "baseline_wh": b1["TST-0003"], "actual_wh": a1["TST-0003"] + 700,
        "credit_wh": max(0, b1["TST-0003"] - a1["TST-0003"] - 700)}
    event("TE-02", t0 + 28 * 86400)
    packets.append(he.settle(t0 + 38 * 86400, "TEST", "TST", "TE-02", "TE-02/TST/1",
                             [{"event_id": "TE-01", "slot": "TST-0003"}]))
    out = []
    for p in packets:
        d = check_packet(ch, "TST", p)
        lg.ack("TST", t0 + 39 * 86400, {"settlement_id": d["settlement_id"], "result": "OK", "code": "",
                                        "packet_sha256": hashlib.sha256(p).hexdigest()})
        out.append({"packet": p.decode("ascii"), "expect": "accept", "cents_due": d["cents_due"],
                    "cents_payable": d["cents_payable"]})
        bad = dict(json.loads(p), M=str(int(d["M"]) + 1000))
        try:
            fh.verify_settlement(("flexhours-test", "TEST", "TST", d["settlement_id"]),
                                 bytes.fromhex(d["items_digest"]), fh.dec(bytes.fromhex(d["C_M"])),
                                 int(bad["M"]), int(d["e"], 16), int(d["s"], 16))
            raise AssertionError("false total accepted")
        except fh.Reject as err:
            assert err.code == "E13"
        out.append({"name": "the packet above with M one cent higher; packet hash check skipped",
                    "M": bad["M"], "expect": "reject", "code": "E13"})
    return {"invented_readings": values, "transactions": log, "packets": out,
            "final_state": {k: ch.state[k] for k in sorted(ch.state)}}


def build():
    q = b"QUUX-V01-CS02-with-P256_XMD:SHA-256_SSWU_RO_"
    good = credit_cases()
    gate = [({"c%02d" % i: 10 for i in range(15)}, [], True), ({"c%02d" % i: 10 for i in range(14)}, [], False),
            ({**{"c%02d" % i: 10 for i in range(14)}, "c14": 0}, [], False),
            ({**{"c%02d" % i: 1 for i in range(85)}, "big": 15}, [], True),
            ({**{"c%02d" % i: 1 for i in range(84)}, "big": 15}, [], False),
            ({**{"c%02d" % i: 1 for i in range(84)}, "big": 15}, ["big"], True),
            ({**{"c%02d" % i: -10 for i in range(15)}}, [], True)]
    for c, ad, want in gate:
        assert fh.release_gate(c, ad) == want
    return {
        "about": "Flex Hours settlement protocol 1.0 test vectors. All customers, readings and keys are invented.",
        "protocol": fh.PROTOCOL,
        "parameters": {"curve": "P-256", "G": hx(fh.G), "H": hx(fh.H), "H_msg": fh.H_MSG.decode(),
                       "H_dst": fh.H_DST.decode(), "N_BITS": fh.N_BITS, "proof_len": fh.PROOF_LEN},
        "hash_to_curve_rfc9380_J_1_1": [{"dst": q.decode(), "msg": m, "point": hx(fh.hash_to_curve(m.encode(), q))}
                                        for m in ("", "abc")],
        "hash_to_scalar": [{"tag": t, "fields_hex": [f.hex() for f in fs], "scalar": fh.i32(fh.hash_to_scalar(t, *fs)).hex()}
                           for t, fs in (("TEST", []), ("TEST", [b""]), ("TEST", [b"a", b"bc"]), ("TEST", [b"ab", b"c"]))],
        "commit": [{"v": v, "r": fh.i32(r).hex(), "C": hx(fh.commit(v, r))}
                   for v, r in ((0, 1), (1, 1), (24000000, 2), (5, fh.Q - 1))],
        "credit_proofs": good,
        "credit_proofs_to_reject": credit_rejects(good),
        "rounding": [{"M": str(m), "cents": fh.cents(m)} for m in (0, 499, 500, 1499, 1500, 2500, 210 * 12345, -500, -499, -1500)],
        "release_gate": [{"amounts": c, "addendum": ad, "may_release": w} for c, ad, w in gate],
        "settlement": settlement_cases()}


if __name__ == "__main__":
    data = json.dumps(build(), indent=1, sort_keys=False)
    with open(OUT, "w", newline="\n") as f:
        f.write(data + "\n")
    print("wrote", OUT, len(data), "bytes, sha256", hashlib.sha256((data + "\n").encode()).hexdigest())
```

## reference\_code/README.md

[Open the file](output/reference_code/README.md) · text, 2 KB

# Flex Hours protocol 1.0: reference code

Python 3.8 or later. No packages to install, no network.

    python3 test_flexhours.py          # about 30 s: vectors, rule checks, why v0.4 changed
    python3 make_vectors.py            # rebuilds vectors/flexhours_v1.0_vectors.json, byte for byte
    python3 run_pilot.py mdms_event_extract.xlsx --ledger pilot_ledger_export.jsonl
                                       # about 3 min: makes and checks all 18 pilot settlements

| File | What it is |
|---|---|
| `flexhours.py` | Curve, commitments, credit proof, settlement proof, release gate |
| `channel.py` | The chaincode rules as an in-memory model, with the spec's error codes |
| `headend.py` | The Company's side (make) and the aggregator's side (check) |
| `run_pilot.py`, `make_vectors.py`, `test_flexhours.py` | The three commands above |
| `vectors/flexhours_v1.0_vectors.json` | Test vectors. Invented customers and keys; may go to aggregators |
| `vectors/pilot_18_proofs.json` | The 672 pilot credit proofs, no amounts. For load tests |
| `go_check/main.go` | Optional. Checks both files with the Go standard library only, and times it |

`run_pilot.py` also writes `pilot_18_results.csv`, by default to `../internal_figures`.
That file has the amounts. It is customer energy usage data: do not pass it on with the code.
Each run draws new blinding, so `pilot_18_proofs.json` differs from run to run.

The pilot meter keys are not used and must not be added. They still open the pilot ledger.

This code is not constant time and has not run on Fabric. It shows what is correct; it is not for production.

## reference\_code/run\_pilot.py

[Open the file](output/reference_code/run_pilot.py) · Python code, 8 KB

```
#!/usr/bin/env python3
"""
run_pilot.py - makes and checks a 1.0 settlement for each of the 18 pilot
settlements (6 events x 3 aggregators), from the MDMS extract.

    python3 run_pilot.py ../../inputs/mdms_event_extract.xlsx \
            --ledger ../../inputs/pilot_ledger_export.jsonl

Writes two files:
  vectors/pilot_18_proofs.json         commitments and proofs only. Slots are in
                                       random order; keys and blinding are fresh
                                       and are thrown away. No amount in it.
  --internal DIR/pilot_18_results.csv  the amounts. Customer energy usage data,
                                       and not for aggregators: see CEUD-07.

The pilot meter keys are not needed and are not read.
"""
import argparse
import csv
import datetime
import hashlib
import json
import os
import secrets
import time
import xml.etree.ElementTree as ET
import zipfile

import flexhours as fh
from channel import Channel
from headend import HeadEnd, check_packet, recheck_credits

AGG = {"Northbeam Flex": "NBF", "Harborline Energy Services": "HES", "Twin Ports Load Partners": "TPL"}
RATE, SEASON, CHANNEL = 350, "P2026", "flexhours-pilot-rerun"
NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"


def read_xlsx(path):
    """Sheet name -> list of dicts. Enough of the format for the MDMS extract."""
    z = zipfile.ZipFile(path)
    shared = []
    if "xl/sharedStrings.xml" in z.namelist():
        shared = ["".join(t.text or "" for t in si.iter(NS + "t"))
                  for si in ET.fromstring(z.read("xl/sharedStrings.xml"))]
    rels = {r.get("Id"): r.get("Target") for r in ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))}
    out = {}
    for sh in ET.fromstring(z.read("xl/workbook.xml")).iter(NS + "sheet"):
        target = rels[sh.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id")]
        root, rows = ET.fromstring(z.read("xl/" + target.lstrip("/").replace("xl/", "", 1))), []
        for row in root.iter(NS + "row"):
            cells = {}
            for c in row.iter(NS + "c"):
                col = "".join(ch for ch in c.get("r") if ch.isalpha())
                v, t = c.find(NS + "v"), c.get("t")
                if t == "inlineStr":
                    cells[col] = "".join(x.text or "" for x in c.iter(NS + "t"))
                elif v is not None:
                    cells[col] = shared[int(v.text)] if t == "s" else v.text
            rows.append(cells)
        head = rows[0] if rows else {}
        out[sh.get("name")] = [{head[k]: r.get(k) for k in head} for r in rows[1:]]
    return out


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser()
    ap.add_argument("extract")
    ap.add_argument("--ledger", help="pilot ledger export, to compare with what was paid")
    ap.add_argument("--proofs", default=os.path.join(here, "vectors", "pilot_18_proofs.json"))
    ap.add_argument("--internal", default=os.path.join(here, "..", "internal_figures"))
    args = ap.parse_args()

    x = read_xlsx(args.extract)
    who = {p["meter_no"]: p for p in x["Participants"]}
    read = {(r["event_id"], r["meter_no"]): (int(r["baseline_wh"]), int(r["actual_wh"])) for r in x["Event_Readings"]}
    events = [(e["event_id"], datetime.datetime(1899, 12, 30) + datetime.timedelta(days=float(e["date"])))
              for e in x["Events"]]
    paid = {}
    if args.ledger:
        with open(args.ledger) as f:
            for t in map(json.loads, f):
                if t["type"] == "SETTLE":
                    paid[(t["event_id"], t["aggregator"])] = (t["net_wh"], int(t["payment_usd"].replace(".", "")))

    ch = Channel(CHANNEL, AGG.values())
    he = HeadEnd(ch)
    slot = {}
    for name, code in AGG.items():
        ms = [m for m, p in who.items() if p["aggregator"] == name]
        secrets.SystemRandom().shuffle(ms)
        slot.update({m: "%s-%04d" % (code, i) for i, m in enumerate(ms, 1)})
        ch.put_roster("VPL", 0, {"season": SEASON, "agg": code, "version": 1, "file_sha256": secrets.token_hex(32),
                                 "slots": [slot[m] for m in ms]})

    results, public = [], []
    for ev, day in events:
        t0 = int(day.replace(tzinfo=datetime.timezone.utc).timestamp())
        ch.put_event("VPL", t0, {"event_id": ev, "season": SEASON, "mode": "LIVE", "rate": RATE,
                                 "notice_ts": t0 + 1, "start_ts": t0 + 2, "end_ts": t0 + 3})
        for name, code in AGG.items():
            ms = sorted((m for m in who if who[m]["aggregator"] == name), key=slot.get)
            b = {slot[m]: read[(ev, m)][0] for m in ms}
            a = {slot[m]: read[(ev, m)][1] for m in ms}
            t = time.time()
            he.baselines(t0, ev, code, b)
            he.readings(t0 + 10, ev, code, a)
            sent = he.credits(t0 + 20, ev, code, b)                 # the model chaincode verifies every proof here
            t_make = time.time() - t
            # Pilot figures are worked out here for the books, not released, so the gate is off.
            pk = he.settle(t0 + 30, SEASON, code, ev, "%s/%s/1" % (ev, code), enforce_gate=False)
            t = time.time()
            recheck_credits(ch, sent)                               # the aggregator, from its own copy
            p = check_packet(ch, code, pk)
            t_check = time.time() - t
            # Independent of the protocol: the tariff applied straight to the MDMS values.
            due = sum(max(0, b[s] - a[s]) for s in b)
            assert p["M"] == str(RATE * due) and p["cents_due"] == (due * RATE + 500) // 1000
            net = sum(b[s] - a[s] for s in b)
            p_net, p_cents = paid.get((ev, name), (net, (net * RATE + 500) // 1000))
            assert p_net == net
            results.append({"event_id": ev, "aggregator": name, "customers": len(b), "net_wh_paid_on": net,
                            "credited_wh_1_0": due, "paid_usd": "%.2f" % (p_cents / 100),
                            "due_usd_1_0": "%.2f" % (p["cents_due"] / 100),
                            "difference_usd": "%.2f" % ((p["cents_due"] - p_cents) / 100), "proofs_verified": len(b)})
            h, blob = sent[0]
            public.append({"event_id": ev, "agg": code, "season": SEASON, "channel": CHANNEL,
                           "rows": [dict(r, C_B=ch.get("BASE", ev, r["slot"])["C"], C_A=ch.get("READ", ev, r["slot"])["C"],
                                         proof=blob[i * fh.PROOF_LEN:(i + 1) * fh.PROOF_LEN].hex())
                                    for i, r in enumerate(h["rows"])],
                           "items_digest": ch.get("SETTLE", p["settlement_id"])["items_digest"],
                           "C_M": ch.get("SETTLE", p["settlement_id"])["C_M"], "expect": "accept"})
            for r in public[-1]["rows"]:
                r.pop("salt")                                       # no use without the key, which is gone
            print("%s %-27s %3d proofs  make %5.1f s  check %5.1f s  OK" % (ev, name, len(b), t_make, t_check))

    os.makedirs(args.internal, exist_ok=True)
    with open(os.path.join(args.internal, "pilot_18_results.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, list(results[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(results)
    with open(args.proofs, "w", newline="\n") as f:
        json.dump({"about": "The 18 pilot settlements re-run under protocol 1.0: commitments and proofs only. "
                            "Amounts are customer energy usage data and are deliberately not here.",
                   "protocol": fh.PROTOCOL, "H": fh.enc(fh.H).hex(), "settlements": public}, f, separators=(",", ":"))
        f.write("\n")
    tot = [sum(int(r[k].replace(".", "")) for r in results) for k in ("paid_usd", "due_usd_1_0", "difference_usd")]
    print("18 settlements verified. Paid %.2f, due %.2f, difference %.2f" % tuple(v / 100 for v in tot))


if __name__ == "__main__":
    main()
```

## reference\_code/test\_flexhours.py

[Open the file](output/reference_code/test_flexhours.py) · Python code, 10 KB

```
#!/usr/bin/env python3
"""
test_flexhours.py - checks the code against the vectors, the channel rules
against deliberate mistakes, and shows on invented data why v0.4 had to change.

    python3 test_flexhours.py
"""
import hashlib
import hmac
import json
import os
import unittest

import flexhours as fh
import make_vectors
from channel import Channel
from headend import HeadEnd, check_packet

with open(make_vectors.OUT) as f:
    V = json.load(f)
by = bytes.fromhex


def pt(h):
    return fh.dec(by(h))


class Vectors(unittest.TestCase):
    def test_file_rebuilds_byte_for_byte(self):
        self.assertEqual(json.loads(json.dumps(make_vectors.build())), V)

    def test_rfc9380_published_points(self):
        # RFC 9380 appendix J.1.1, typed in here and not computed.
        want = {"": "032c15230b26dbc6fc9a37051158c95b79656e17a1a920b11394ca91c44247d3e4",
                "abc": "020bb8b87485551aa43ed54f009230450b492fead5f1cc91658775dac4a3388a0f"}
        for c in V["hash_to_curve_rfc9380_J_1_1"]:
            self.assertEqual(c["point"], want[c["msg"]])
            self.assertEqual(fh.enc(fh.hash_to_curve(c["msg"].encode(), c["dst"].encode())).hex(), want[c["msg"]])

    def test_credit_proofs(self):
        for c in V["credit_proofs"]:
            x = fh.verify_credit(tuple(c["context"]), pt(c["C_B"]), pt(c["C_A"]), by(c["proof"]))
            self.assertEqual(x, fh.commit(c["credit_wh"], int(c["r"]["X"], 16)), c["name"])
            self.assertTrue(fh.verify_opening(c["C_A"], c["actual_wh"], c["r"]["A"]))
            self.assertFalse(fh.verify_opening(c["C_A"], c["actual_wh"] + 1, c["r"]["A"]))

    def test_credit_proofs_to_reject(self):
        for c in V["credit_proofs_to_reject"]:
            with self.assertRaises(fh.Reject, msg=c["name"]) as e:
                fh.verify_credit(tuple(c["context"]), pt(c["C_B"]), pt(c["C_A"]), by(c["proof"]))
            self.assertEqual(e.exception.code, c["code"], c["name"])

    def test_replay_settlement_transactions(self):
        s, ch = V["settlement"], Channel("flexhours-test", ["TST"])
        acks = [t for t in s["transactions"] if t["fn"] == "ack"]
        for t in s["transactions"]:
            if t["fn"] != "ack":
                getattr(ch, t["fn"])(t["caller"], t["ts"], t["header"], *([by(t["proofs"])] if "proofs" in t else []))
        for p in s["packets"]:
            if "packet" in p:
                self.assertEqual(check_packet(ch, "TST", p["packet"].encode())["cents_payable"], p["cents_payable"])
                with self.assertRaises(fh.Reject):
                    check_packet(ch, "TST", p["packet"].replace('"cents_due": ', '"cents_due": 1').encode())
        for t in acks:
            ch.ack(t["caller"], t["ts"], t["header"])
        self.assertEqual(ch.state, s["final_state"])
        # The amount agrees with the tariff worked by hand from the invented readings.
        r = s["invented_readings"]
        want = 210 * sum(v["credit_wh"] for v in r["TE-01"].values()) \
            - 210 * r["TE-01"]["TST-0003 after correction"]["credit_wh"] \
            + 350 * sum(v["credit_wh"] for v in r["TP-01"].values())
        self.assertEqual(json.loads(s["packets"][0]["packet"])["M"], str(want))


class ChannelRules(unittest.TestCase):
    """What the chaincode must refuse. Times are in seconds."""

    def setUp(self):
        self.ch = ch = Channel("t", ["AAA", "BBB"])
        self.slots = ["AAA-%04d" % i for i in range(1, 19)]
        ch.put_event("VPL", 0, {"event_id": "E1", "season": "S", "mode": "LIVE", "rate": 210,
                                "notice_ts": 100, "start_ts": 200, "end_ts": 300})
        ch.put_roster("VPL", 0, {"season": "S", "agg": "AAA", "version": 1, "slots": self.slots, "file_sha256": "0" * 64})
        self.he = HeadEnd(ch)
        self.b = {s: 10000 + i for i, s in enumerate(self.slots)}
        self.a = {s: 7000 if i else 12000 for i, s in enumerate(self.slots)}

    def refuse(self, code, f, *a, **k):
        with self.assertRaises(fh.Reject) as e:
            f(*a, **k)
        self.assertEqual(e.exception.code, code)

    def test_order_and_completeness(self):
        he, s0 = self.he, self.slots[0]
        self.refuse("E06", he.baselines, 100, "E1", "AAA", self.b)                       # after notice
        self.refuse("E08", he.baselines, 50, "E1", "AAA", {s: 1 for s in self.slots[1:]})  # one left out
        self.refuse("E03", he.readings, 400, "E1", "AAA", self.a)                        # baselines not closed
        rec = he._record(self.ch.get("EVENT", "E1"), "AAA", s0, "B", 1, self.b[s0])
        self.ch.post_base("VPL", 60, {"event_id": "E1", "agg": "AAA", "rows": [rec]})
        self.ch.close_base("VPL", 60, {"event_id": "E1", "agg": "AAA", "n": 18, "roster_version": 1})
        self.refuse("E06", self.ch.post_base, "VPL", 70, {"event_id": "E1", "agg": "AAA", "rows": [rec]})
        self.refuse("E03", he.readings, 250, "E1", "AAA", self.a)                        # event still running
        self.refuse("E01", self.ch.post_read, "AAA", 400, {"event_id": "E1", "agg": "AAA", "rows": []})

    def ready(self):
        self.he.baselines(50, "E1", "AAA", self.b)
        self.he.readings(400, "E1", "AAA", {s: v for s, v in self.a.items() if s != self.slots[5]})
        self.he.readings(400, "E1", "AAA", {self.slots[5]: 0}, "PROVISIONAL", "R02")

    def test_provisional_then_settle(self):
        he, s5 = self.he, self.slots[5]
        self.ready()
        self.refuse("E09", he.credits, 500, "E1", "AAA", self.slots)                     # zero placeholder never pays
        he.readings(450, "E1", "AAA", {s5: 7000}, "FINAL", "R02")
        self.refuse("E08", he.settle, 500, "S", "AAA", "E1", "E1/AAA/1")                # no credits yet
        he.credits(500, "E1", "AAA", self.slots)
        he.readings(510, "E1", "AAA", {s5: 7100}, "FINAL", "R02")
        self.refuse("E08", he.settle, 520, "S", "AAA", "E1", "E1/AAA/1")                # credit out of date
        he.credits(530, "E1", "AAA", [s5])
        pk = he.settle(540, "S", "AAA", "E1", "E1/AAA/1")
        due = sum(max(0, self.b[s] - (7100 if s == s5 else self.a[s])) for s in self.slots)
        self.assertEqual(check_packet(self.ch, "AAA", pk)["M"], str(210 * due))
        self.refuse("E11", he.settle, 550, "S", "AAA", "E1", "E1/AAA/2")
        self.refuse("E01", self.ch.ack, "BBB", 560, {"settlement_id": "E1/AAA/1"})
        # a single customer's later correction may not go out on its own
        he.readings(600, "E1", "AAA", {s5: 7300}, "FINAL", "R01")
        he.credits(600, "E1", "AAA", [s5])
        self.refuse("GATE", he.settle, 610, "S", "AAA", None, "C/AAA/1", [{"event_id": "E1", "slot": s5}])

    def test_event_held_by_the_gate_is_carried_whole(self):
        he, big = self.he, self.slots[1]
        self.b[big] = 900000                                                             # one customer over 15 percent
        self.ready()
        he.readings(450, "E1", "AAA", {self.slots[5]: 7000}, "FINAL", "R02")
        he.credits(500, "E1", "AAA", self.slots)
        self.refuse("GATE", he.settle, 510, "S", "AAA", "E1", "E1/AAA/1")
        self.ch.put_event("VPL", 600, {"event_id": "E2", "season": "S", "mode": "LIVE", "rate": 210,
                                       "notice_ts": 700, "start_ts": 800, "end_ts": 900})
        he.baselines(650, "E2", "AAA", {s: 800000 for s in self.slots})
        he.readings(950, "E2", "AAA", {s: 100000 for s in self.slots})
        he.credits(960, "E2", "AAA", self.slots)
        carry = [{"event_id": "E1", "slot": s} for s in self.slots]
        self.refuse("E12", he.settle, 970, "S", "AAA", "E2", "E2/AAA/1", carry[1:])
        self.refuse("E12", he.settle, 970, "S", "AAA", "E2", "E2/AAA/1", carry, 100)     # nothing was paid before
        p = check_packet(self.ch, "AAA", he.settle(970, "S", "AAA", "E2", "E2/AAA/1", carry))
        due = 18 * 700000 + sum(max(0, self.b[s] - (7000 if s == self.slots[5] else self.a[s])) for s in self.slots)
        self.assertEqual(p["M"], str(210 * due))

    def test_batch_limit(self):
        row = {"slot": "x", "C": "", "salt": "", "rev": 1, "status": "FINAL", "code": ""}
        rows = [dict(row, slot="AAA-%04d" % i) for i in range(201)]
        self.refuse("E10", self.ch.post_credit, "VPL", 1, {"event_id": "E1", "agg": "AAA", "rows": rows}, b"")


class WhyNotV04(unittest.TestCase):
    """The two breaks in the v0.4 draft, on invented readings."""

    def setUp(self):
        self.h = int.from_bytes(hashlib.sha256(b"VPL-FLEXHOURS-PILOT-H").digest(), "big")
        self.H = fh.mul(self.h, fh.G)

    def com(self, v, r):
        return fh.add(fh.mul(v, fh.G), fh.mul(r, self.H))

    def test_total_can_be_opened_to_any_number(self):
        s, r = 300000, fh.fresh_nonce()
        false_s = 100000
        false_r = (r + (s - false_s) * pow(self.h, fh.Q - 2, fh.Q)) % fh.Q
        self.assertEqual(self.com(s, r), self.com(false_s, false_r))

    def test_repost_shows_the_change(self):
        r = int.from_bytes(hmac.new(b"k" * 32, b"EV|A", hashlib.sha256).digest(), "big") % fh.Q
        c1, c2 = self.com(0, r), self.com(4321, r)           # code R02: zero, then the reading
        diff, n, acc = fh.sub(c2, c1), 0, fh.INF
        while acc != diff:
            acc, n = fh.add(acc, fh.G), n + 1
        self.assertEqual(n, 4321)                            # found from the two ledger records alone

    def test_v1_repost_shows_nothing_usable(self):
        k = b"k" * 32
        a = ("c", "s", "AAA", "E1", "AAA-0001", "A")
        self.assertNotEqual(fh.blinding(k, *a, 1, b"1" * 16), fh.blinding(k, *a, 2, b"2" * 16))
        self.assertNotEqual(fh.blinding(k, *a, 1, b"1" * 16), fh.blinding(k, *a, 1, b"2" * 16))

    def test_log_of_new_h_is_not_the_label_hash(self):
        for m in (fh.H_MSG, fh.H_DST, fh.H_DST + fh.H_MSG):
            self.assertNotEqual(fh.mul(int.from_bytes(hashlib.sha256(m).digest(), "big"), fh.G), fh.H)


if __name__ == "__main__":
    unittest.main(verbosity=2)
```

## reference\_code/vectors/flexhours\_v1.0\_vectors.json

[Open the file](output/reference_code/vectors/flexhours_v1.0_vectors.json) · JSON data, 807 KB

```
{
 "about": "Flex Hours settlement protocol 1.0 test vectors. All customers, readings and keys are invented.",
 "protocol": "FLEXHOURS-1.0",
 "parameters": {
  "curve": "P-256",
  "G": "036b17d1f2e12c4247f8bce6e563a440f277037d812deb33a0f4a13945d898c296",
  "H": "02393f4bfa6deea2552f61e7eb414785ba9997b56819f5cb6d2ac26493d20ca692",
  "H_msg": "VPL-FLEXHOURS-S2-H",
  "H_dst": "FLEXHOURS-1.0-with-P256_XMD:SHA-256_SSWU_RO_",
  "N_BITS": 25,
  "proof_len": 3353
 },
 "hash_to_curve_rfc9380_J_1_1": [
  {
   "dst": "QUUX-V01-CS02-with-P256_XMD:SHA-256_SSWU_RO_",
   "msg": "",
   "point": "032c15230b26dbc6fc9a37051158c95b79656e17a1a920b11394ca91c44247d3e4"
  },
  {
   "dst": "QUUX-V01-CS02-with-P256_XMD:SHA-256_SSWU_RO_",
   "msg": "abc",
   "point": "020bb8b87485551aa43ed54f009230450b492fead5f1cc91658775dac4a3388a0f"
  }
 ],
 "hash_to_scalar": [
  {
   "tag": "TEST",
   "fields_hex": [],
   "scalar": "14d56619b00258fc986a66126d2367387d5f7489aac9cc4690db9448b5b5ec66"
  },
  {
   "tag": "TEST",
   "fields_hex": [
    ""
   ],
   "scalar": "2df1cf21827177c97579c354eb6b841a2e0a93d94d9538339f6708c6aacf83dc"
  },
  {
   "tag": "TEST",
   "fields_hex": [
    "61",
    "6263"
   ],
   "scalar": "04372d8bf629009c3623723af3eccf372cb982293439137d184d674e06ae1f38"
  },
  {
   "tag": "TEST",
   "fields_hex": [
    "6162",
    "63"
   ],
   "scalar": "2782223f991d443b962a96e8f8cafddce5dd631a4e66f8e6c8b93001dba882c4"
  }
 ],
 "commit": [
  {
   "v": 0,
   "r": "0000000000000000000000000000000000000000000000000000000000000001",
   "C": "02393f4bfa6deea2552f61e7eb414785ba9997b56819f5cb6d2ac26493d20ca692"
  },
  {
   "v": 1,
   "r": "0000000000000000000000000000000000000000000000000000000000000001",
   "C": "032de947131734fb332fcab3441473a1682a62854ca134c484e85ffe737f7f817d"
  },
  {
   "v": 24000000,
   "r": "0000000000000000000000000000000000000000000000000000000000000002",
   "C": "025dc97a7d7bd8b85441f9ecb75eac367248e01d82137793da0842db20726aa9c5"
  },
  {
   "v": 5,
   "r": "ffffffff00000000ffffffffffffffffbce6faada7179e84f3b9cac2fc632550",
   "C": "036d5c2e35a99f0ba72b0bbd782b1201fea72bf38be919232a1f04a413f681f21d"
  }
 ],
 "credit_proofs": [
  {
   "name": "used less than baseline",
   "slot_key": "0f71199656304440b621d95ae60ea8e9d818a2d4e58bc33f1c143d5ac401eb71",
   "context": [
    "flexhours-test",
    "TEST",
    "TST",
    "TE-01",
    "TST-0001",
    "1",
    "1",
    "1"
   ],
   "baseline_wh": 18250,
   "actual_wh": 13900,
   "credit_wh": 4350,
   "salt": {
    "B": "282f0d41d871ba75459300d0362e803f",
    "A": "bc3056106c1721bba5c73fbd63328b48",
    "X": "9d045e5bbd83367edab8dbf1d24a07bd"
   },
   "r": {
    "B": "dcd2b8ddbfd886c50188a1cf20b9413e4d2de6ac1e90bb16e495e87ab3ab996f",
    "A": "0b0314fedb884570a32c6dec598ae5eaa2b15f9380060098f5a2ebd1da2558ec",
    "X": "e0c9993a71d28af4caef56b1c61655909652cc5f411fc183db72be48d932a02b"
   },
   "C_B": "0357170eb78b9a6bb0da44e3c1c1a0c32012fb8d8f5e9b24e4989474a41ca8447a",
   "C_A": "03abebbf83693093416636692864b100a56b780ab6f4ac090919f02e911f85d05b",
   "X": "02a4b233f4e4c335d5914031f9b231391551f55045eccdcb88d81ef9528fb45ac2",
   "nonces_in_order_drawn": [
    "97750b0bde540bb82a9478d7ab1c8a9efa9f835ab1431f0b696aa6517a9f552a",
    "e1cdfccbc377eff46c0f127286ac75104a5cf105e9c0d78ea8e293441b85e8b5",
    "aee8f5446294172574c601c3b68ca16cfbeb8bc3c1ef592f956a605ed6b157ea",
    "0aa93743ee119f91acf4e3f1c5b46240b7cbc5bf08fb8f607869c1d6913eb1b5",
    "935b3f9401a491741ce785600c3c7ba6876a11b7cb86643e0868940bbfca8e12",
    "17be1d03e7b253bfa363ebf34a55bdb227b89a4096b9768d4a338d26280b287d",
    "a47bdc5e514f5c69b1c96179ea5fe65798700e56b96145f2b28398b62f7f718a",
    "0a6164828cd7b406d2cbe8963ed52123f16550e38dd02ef600774b9c9d591185",
    "3834382425c23a109afd460d7cf63c517bf06c195279c22ccca53a92659923d5",
    "3e7efc46b7b478114257b841391db765fa2e98f7e0dd45fb62b1ffb87fbdb1e7",
    "c9131422c8001b10d065d0bb6c1cbc61c2fe2d970175238c605ef30654fbb705",
    "5f18937da7399ae4b5dbaae2cc6a84906b7336eda647f4c99dbcc5d4e8e909bc",
    "6b5c79770c34f73bffcc5719bae3ebfeb90ec24b117b2b35ad41afeea8387d51",
    "9d29652029337f8dde572ecaf2a03f58bdcd500d451183b71f44f952e355cf0a",
    "6008a23dc84a8f9012eb00685ad947a9807cb7f78e47f95d9ed1c9f81691fc9f",
    "2b693424e0e5cf3215edf5ef54d0f4465274fd4891f035e52860289cc190ac31",
    "f47f21733e59b3e2df4143b1fad48b53695bbc746400f549290f6bcbed14e845",
    "82fd88477d9c3167a8ec93c6a8bd13daca1d9ad52d4e560852367a5e354d6f85",
    "1396d68b6e16ba817fbadc98568a6abbaf55441233fd1df3412cf61af303c7ea",
    "d5cf8d37210bcdac43baa16808ae86745c5b316a15856d73417a60ab9d7aa655",
    "abe243ec44fc889f0eac66f94b660911b041d0e1e13cb2fca9f47b14ae59c7e2",
    "480dc519297b758442352c8415bf27d68e19f0e0002108ebc3a40f5d2ce29098",
    "6a038a42a07e0e58df524949c06eccfde45a43673484fe7769b121b2c0d565cf",
    "296e2b521805a24428af0664fab78fee3f906047b2a774a418043aade596a02d",
    "a1f02f7705e978ea57434c3b0beeb432a9368076bbec140b8d1ef5658cb1dcdf",
    "3bb8009da3cc8291316f286dd912ac891e180cdb5526142f14f8c64cbc59f5cd",
    "53c447e264b1518235e0ecd15fc2c8c64b7cdf20e79e93c59e286632fa052107",
    "1dd851f9166d0c466d7801c2d66d87a7f83652b043dba0daf06007a96df63250",
    "2bd39f536b5ca78b77e84b684e8f85a373732755d0e80e347f8243df266e0fe4",
    "9906cb8da3131502060afb1840b242b3f26899efbdb03fb072c8acfb6fbd84cb",
    "fa8858fb08f81887f10c03b6293279c6e4124af12baf7674885c31468956104d",
    "fb5e08a12fccb157d5b909f503a35b81b13205d8751afea3ec322017d647761e",
    "a2e83b33de624dc69183cac091219626935034a6ba9cb3ed10f480e7c2d3d3b7",
    "8681145c77c357fc31fd1aeb5049f15dd4ecd1aa1590fffdfab87adae8cadaf6",
    "a5e0aaafe271c1b03fad82b5d527b19913c17a1b5801a70233efed5ea4ef2879",
    "d782f5a4f81a990cf7b2646ef4652b7c7f2879a795318c4b00a45a32c84adad5",
    "24287c008b8c7ef58e2a1b063472a8b44f7d7ca160f4d5806db3d7c9381d8229",
    "5bb945182a2e07c5eefa506bcbd429d35f9f92628caf8d86ffe68bde9980fd1f",
    "63e009be0b736b5def6b65bb85202f9adb227b877a5b103d1d2c26e69aae0608",
    "92499ecaf2dee64ce9ee8756cae1933b941edec166e0778934362c716518cff8",
    "e2b8fd2ec30c501dddac0eff310b4189e0ea8bbe87dceb691a97424d4f7360cb",
    "6fe87bb36e5b637ca6e6989ed40a4c3e35cba7854bd91f051b9bddad1c5cf090",
    "4101383ae4ab92323ca105988779243742890fff860e68d07c5beaf5b7e7bf0d",
    "376e7aa8a55ba2ed6084cf3fe8fedf6baae39f43c7f54436c16b46215b3b8903",
    "e55d877730843e9a3eea6ed39302b69aab2dc20498e59c4dab4170a807596c0b",
    "31129fda63a198dedfd254b22100157d76166d303855f2a5dc63d534c7598664",
    "eeefdb8cbf9e49cff94e0adb9cb75e724f0b1dd3881e3317db8904cd78191b80",
    "e5d0324d8ea3a063bf853a98afe341cabf3ff200a0cf8afc36503fb7a15a2914",
    "0aba48c63fe3ced27c4891dba166b4b13883ac80be14d609de013de77ad92e21",
    "d64cdcbfbe966baa43a99516eefe5876d4a0159c755cfcff4a6f5c14e8424f85",
    "a84509f3a3a1bc84a2102f5583058f4097d15b10a942a14a4f41292b3c6c1683",
    "4cb3f3a7dae386792bd1cbd3c4f0b6ec7546b2cf0a02c139f553736a3b24aecb",
    "38ec7c5c861f62b1c94c8eadce573455525360ecdf110ed7b891fe17dcc74b76",
    "7b4882b3722e86ff8742919456b2caa8944045cc1e52aa30e1a473425ef96dfb",
    "e53e8fe68b95690e8c23ef450b8e70e26f7661bca64c1811641c9e28b1734522",
    "387ad2fc1b41227f6e6694c3afd41852fa0f65c41e747d7ac59746e0f4129fe2",
    "ee2f42031910f85a9f60799116ef00ffb6cc5684425069159b9b1a6a7a5137bb",
    "b533e8f118abc5c7837c7f4f6e504e2afa6d6de94ec551de4f94b159b3c08f5a",
    "7c0b77e6607030a020a0b37237f4cf7f2ad67e8bf146853f210f21bce18d3578",
    "be914fdec6a71bfdc89f9c5fd5e853ab0664f60d457f0726ea51b5bdc586b36f",
    "b6e359c7183ac32bec7146c366148608a78dee79707f96247998ef03d88ba1b5",
    "0a390e421597c80727766a75b814c081e688eb1e6186c9eb054920bf23bbf449",
    "433645fc5b5bb6c4de64301a54f4007cb53175d833a66b9531e67b1cb7985d1a",
    "8f9e4321aeb05bd2204bd92120b648b6934d27acef6a1f2b71b3d58ea5009831",
    "d7c7acea92ebb4df087045c5a2a98727e8ed59114f700c1a9afc2451386a1029",
    "dc6cc22f85bfb9f365fc3a340a392c05a4c2348125f27b54bf5453dae70d1107",
    "836bdf7eae08318631dfeed10e099fdb4e17321c0d82508edd552f406f5ff5d3",
    "c70f2037571a1640bdbbe85612f70dc75fe31fae223a4c8af544759e274b7634",
    "613e8977625833d9abe1492641e606a9830292d64fb6a3379959cd6382187402",
    "b8ef47b62737245635f0e4e6d3cb2af88489f25e953ba3f518373c5ff5eb5db4",
    "b802c5ac879008b8f53389a1c19c5399792fbfa531b1b0abe5df1ee2d8540273",
    "3482f7eb25c8146f3e9b84fae558f797ec8c5bf371aceca858e728ea8ad8a521",
    "f738090eab69d63409021e8d805c82760cbef6eb80a38549e0e17196be7c09e1",
    "8c1667b1c21c197795859c5eb470512d3cc3c8f0bb72bfeca319fdf8b372bd47",
    "489f9e607c8e0cfe21c46f1741eccfc7b8df965b683de725bebb7101d89553e4",
    "f21e69bde608de45507573bb9bff4dd4ab8f87c6f57fd63452f6fd9b836162c6",
    "0c245c1711d9bd0f6889a03168733aca4fdcdf83809221737f34467882661d0b",
    "6d344d62c0e2cdfe0a6eb49d63b0fb60fd8cfc92684e4795cc7c0014c95fb7f4",
    "9eaeec9c30be99f7e9faba1e4a9682ee030d86adc364242f6bdb465b4d40fca8",
    "a36068fb3cdfd1533434074dd23ef2bdaa86d2f7949924a2d494f7665fef00aa",
    "78907da30f08b4ebe079689e69fc307402850eb4836509048b58a532e0d2008e",
    "63dfd71f4a0b6aa07aa0c800523d9a63cc9d7aa62c1bd3639af246766c992ecb",
    "0da400c4c8c6dee96762963f908818f2710c8d65a6035beb35b03aa48afba914",
    "3a8cea3eb221773f76db9b51131bd6f374502309a9446c8ac7b7c77f1510fbdb",
    "4c1a9274b5e04b72355cf82cacc4ea481976147becdde89b46dbbcf2f02f8588",
    "62f42393bf2dd1717f606afd7540e0fd028e57644e75eee39a0ab60888b101fb",
    "e9c8e649713436b38ce739cfbac70ffc4492dcfbd6346ed706e0a0a888151440",
    "8fd3922700282cdcbebbc5d70629ea2dc1a3d3a35cb067ca7d06e6d61e1a3004",
    "923dd2bebd810f775f127557385d4c5192c83703217666701b5822ca6fa0b352",
    "0fdc6443db0df4dd2633561b9fedffb6caf2a0199e241db4e5858045b34054ca",
    "a17723d6fe6e3543e87dd8f3243ef5b308c0963d75ab96bfecd39817b556a017",
    "f726ff848f5598d2c07d1d65659e567bd788fd451a386574f55d3645acc7f2dd",
    "b92882a72efaeea3e549151c5891cfbaeee35574f6d2db257c1802ecb4f955dc",
    "00937c8a0a3862b9f7cd70419fab208ef9e1fe84c484e14428331ccf41a701e0",
    "76cd7312c3c12a0b7bd6380242e80e85fe6f7384c9b0e475ce7e1eda71b952c0",
    "0e587a019ad8a256a6cbb09c1d1730b93b3cca4f8fd618d0899a60a965418cab",
    "c8e130dd8d1977afece73023057dc8b62eb3c654e578dfd7d17fca9e5246466d",
    "9d71da3bea189b90f42512a0703fa788793e97923994f5166294331f07f17cd5",
    "17d89378762bc6bfa6400f1b68526f5756c3f70d6674ea11919baa97c9c3d041",
    "dd0570ee1e4b91b5d939084c1f16f3ba13fd5d075db70c3970e33368159712e5",
    "b043f93d7eec5481e45e01270a356fc50cf7967a0afa4fc582ef4df3178ea166",
    "c051cfda395a901d203f75a0cd6ab9f1777f7cfd0a43d0432f169680bf990ced"
   ],

… (the rest is in the original file)
```

## reference\_code/vectors/pilot\_18\_proofs.json

[Open the file](output/reference_code/vectors/pilot_18_proofs.json) · JSON data, 4.4 MB

```
{"about":"The 18 pilot settlements re-run under protocol 1.0: commitments and proofs only. Amounts are customer energy usage data and are deliberately not here.","protocol":"FLEXHOURS-1.0","H":"02393f4bfa6deea2552f61e7eb414785ba9997b56819f5cb6d2ac26493d20ca692","settlements":[{"event_id":"FH-01","agg":"NBF","season":"P2026","channel":"flexhours-pilot-rerun","rows":[{"slot":"NBF-0001","base_rev":1,"read_rev":1,"credit_rev":1,"C_B":"03a19af17e9907dcc1917b751ff633a2cda34aa908c03b208fd8d97e51489d7f1e","C_A":"022533b550882bb518b517eea11be244b97602f12a7c4f8a9daa669286051abc88","proof":"03fe50baa6b2e943076a02c0fae9f8707985cd5449e3d2eb5d405d7e9b55d5188e023496d11ade9477c42131b304cb4e034f8b68699d17a41aa30f8b51224b40b7b402032ac93edd7fce62e8b0860f0b57c10524a02bd27190332cff0ccd8f45ffca360280d36752ad1358831a1495f32ba08983af1fa8b9571e4a27aa402cd94a937293022ef06028173885c827c6d8dfe9fb9e8ebbc4ac24f2f3291c5bbc6b3e885d8e1d03e3dcf680fa7930a85421b9b02a2017e0e3f87e692254aad39fbc53821d321e3602bc78776c04d1812c25b70f8ad963dee8c1d210211220259c35d3d6704340405f02d71ab7d2ccaa60c40df5b172b24b75054ca15b7e2820e767ad63d86022fd194503f872e727e4a080b947bca7e3fcb5bd31010de14b67066a35398a63be69527e0003d9e8aff5a3220e0038523fe99c8727bd695ba407d932545f0b59b4b791212a310268a1333454db9a2df115031435938309883c9da4a08b7b9776f27521e0db0ffa03411859f0f469faae48d840a83c2f24dd8f6e10b6843f30eb1645813a62605aff0253caf61f3b8b921f7e89dd370ac46c48f2e1e90012d583fc2655d4fa34686f2902a260bfbd03fc857360c7cbe80b95aa21deeda289d216fe96bfba86bb7482ab4303ee758d595f9eb5ca38aabf74f57e62ed1a34d61cd723735607e6e1e54901204a032e255cac7f6e22f2c882781562cfb13d60a548eacd48397db271c27ebad208aa03b21a7652719998f39bada455da1f70eb7bf444cb6b1dad28d2bc98b95b6c213a035c4f365772f61c7e604706702371dbc5128fc1d1410f662b1da9831711bfbd3a0383c657e318ee303a38e9ed0a7daca5435ef26565bab7da121fa8283dfd0e1c58037b09ca04a3b25888ef92cfad19875526f5dda93a0a12cabdc803ec6d367fd471032edfc5526afd7a6b0561a7bed5d1d9fc8f3f0fd80764a9489b775db7051ea77403379dbf9fb952323a2d1438afab78e0a8d859f49876a4a9d44e0523f903731dba03b971e12037da042fc3718f110cbc57acf7870c8cb4efec21935be87efc55710203c90982f78aa37ca907c8a3bc760cdc38fa2580d1a1696b829c9a856951d019a403134b50bb71361a5bb34dc58053069380fd6fb8025426e604802fd1f0b3321c29add2d56ab10548136e2af917dceda9f987c3cd12831ff1c37747345f3aa8502cd1e9bb15874b1dd8f939e56d9671aeff73c448c9a0029d6371d5534436f7084aef5a91ac3575b881ad38bd66e99b915bbefa105dfc7c983425e9d7f28a212d3888ddd6ffa8b69178e17238b51fa98a22b4e9ebf6952f5f47dc153ef720aa4cc4c8eb4ab6faedc3ed10a6692822b8d1732e9b2bab9536de768cbb607e4c196d4e942fce142a6b25503b03696add1c74c48bdf77e4bf820fb18f3cebe79bd0a562faf99269a548aa76699a39fd21108f55eabf9bd6c32479a463fa13a1a01c7f0d371daefe2d37779169c4bfbc90e16fd41064f59cbc455266e37eaf60dc709129c85a012129304ce43b631bab53a861c74fbb4265323133855c9b6fa3d7cb5ea9b8a74af54f28a932bc58c04bcf438cd28f0a3c58d7789d084fd3afe48068cee862864be9fdc855d3a939c49594bfa752f1076b17349b3ba2b8a3adc3d2b7f8389ca935df3a4ac6be20558b62c9fff92eac2520772a9374626eb2a48147b39619c7bb8104eef215e2c98ba02d30c61b5e4d9838f9afbcb5972b8fe754a778f658590f483e696996180a162a825048bffa57c232d9a1dee43d5216e56d4927b4bde7b06fb7e17342a4cd2862ad09bd308a7e7be95e88b33576546d86c1d24fd7f9958e235dc874b7072103adbc852b063e058c0f4b07b625428ee01a8ffe1fdcad2c85228a54f5c91297f7964e8404837863de0d86ef745b583fd25855098d600be2c8429ca3f5464496761a6a713dcb6a29102d0437ddc7b30f458bf30b5755377d170ced61fb04fb4b7898e062020404d8bdcf3e2a189fff9c37b78368c9ad9588105465e3646ed8b593cd6b79deeb4471174d4df45fcc8129e0cb37cb3923a9f7a24c4c1649407627c29e67d8e07f95d3daaf1386a149df65e285a4e9fac67a9dcd8b94b0debc3ce57c4a1f3d5f0ffbb0dbe36446c001916cc85107752fadcbfed0e702b5d8bf09315418c14b7c895a08d70ac3269b177dec61d92d158ac3c000568a198d05995b91e33b8240b9972fdd83c40d67654ead85a2e1e7536b8af9cb4456e3ed91546e256379e874efb5d2a8221711b7e833d6f841f5a0eb6a183aa28e5cad7109eb285ba1db6cd57c1bd3d7c66a5a0918cce74bc214280ef591938a09a6624fe8cd4fe446a1e5b3fbd4be5f2c177d45579d37c071f63a20733a1d64913870afb3f9fc947bd79a83f254e6ba2342e98439620d6dc99ddd2ac9cee3dee8402b2c0d58ea2b0a6bd1b923dc506eee0a3cfec6aa6499dff1fb769ddf722b9c181f1af1988aacb32fff429111a87b53d83f1e3aa69bd2597ec143b56161410d9be84974f7c7d27e8617e411fee41deed58b73e10cc732479aba1fb85b4a766896d196527a5c23ed6cc1eaf837328072dc0654c829f6845685b2623cf10a2edd33e0460c2ef7af55ca85aee74671151c63623f4b2f62613e01ab99b8c9e1edcbdef9ef6db7ce117e4d07bf73c1dfdf2507f8097653f73b21ac5fb338f674462eec70668fdd14bebd8781a5c1d868f96e2943bded8ca8172acd5bce6690f73ddd6f7c29c5de89b17c41f2d932e2e7d0192ec500c1ecb4ecffc161eb8eb3ca636bd8869b37a408387bf39ead2617aa1f9482e7c3f683f40fd52d378a9a0c322b7d2ffa9bdff67aff4750d36cd577a6f007491e40a8feccef54bd09b4044bd18a5ad84932d4a0e683c2ae2c4fb60a0a3dc838ea8c1e87bf17c2cf2d1182c7231c0b184d9d7dd36f323d132b1c0bad55eba00c680675cd4b3f553c3d98261996e6e5a0bf079a22db8219d7df173491ea0f6e83896cff87b312061a4bcd81b08df556a6d66f22f966a9f8ff86e1a15d7f84a56cd08a96ed3d7f3f0d0012d04fe60516ab1e3dda797a6643d6d993e9dab2f1221d5c39a33907e1cfe2679e664cf9693b56e3e192c2e9c89d22025f6f3aaf2294e2b1596456781bd3bafe45dab731d5e8a1691c54ce6e9037a7bf12d7018f95799aa244ba957569ab00cfda598aee9d258ae849e43367d464ad4d585905152c45f79d4dd5dae252a1f95c054bdff91ac09a4023776a5762b83359f7dd667694083a2316ad83ee14eed235468aad89d71a6699f0218ec6bbef774b293c9b0ec1783000286bc66b830b2ec343aba9a38e9248d1ecc54fc1f0b86a684a1698ac7e8d3cdc8025bf1abdf4264287bc6f8c83f358efb39ae6233b6808b881882c56d3bdff20be6c11f5d17b47046bbd9695eecbac7a1cf9cf9ff3bbd34b51fd384a8d026da9b4d6f84ea05e3294b5089edba8b116a35e5ad83b4b58199d9421d363651bbb927d650b2fe66ac28ef8c4d518b5164f75f56b766a891b20b67b366d21b8d8c52831333e5572712e0a9fed780dccc0a83e188bd5add17136ec782ec5e644fca88d36c53ad0d698452695e1541f95f2e7270e13fb772f2e53bd1b2a22188d04d5253c709fbad059a5ff42c01b22b059492345a8457a70f07fa18e3b0184516ecb0a14e6df06d7cf9e2f3de24187bc611a4eb74759d36501cade044edf4b13aa932c0805a3b5c2e258746b0cff5839ea072291bc8d8c9d69f381dd55ffc76b65f6a69ec15d8c18900328dca650b9792c910a3b75bd67fa7f1753ebbf18b138176284591feae69b7dc2102e07c2beb64bb12f2efc0a66dc94c08b447db23cdb24a9f94d155e61f9b00d10fa31b51a129624f6ec006feec24ceaf6ea4669ef517f4354b9e0e8f1d4f33efdd92d72be6a4c65df09151660b3b78eb4337a0404e21d56acc129f14da4391759d81cfe650b8324f53ed9d640b464f027b164f2ae503c1bccaf2ebe849099272f1bc2f2ff770b7bdf5a466241f638c830f731cf164de173e2769512e09c261023a3a1a4c573e84fb642852ba49aef6897fdaed33308bc9ec73f7019e475879664d86a1a63050e967a5d64f2653b3b02e9b516b980b9122ddf59d3435f10083f1e01b7e2067864ecca12b9518e7691a6211e0af21066e693239daa49bf811529c0c0000dbe259343504668d499823a684581ea8cf4297d153724ea13161bd125d4969966f8d6918d446d67c1ab4e4ab96b55ceb3acbe7e16307fa3d5f0270096bb39a701af77327abb1934d95ad5cce1a2da6910911a6801db20479aa377e2f5cc0986c2ce1528629e936d298b3ca4656c163360a4273800d5b8a141a59c08ac556ed2f5fd36e0551813d53717cd2d000c083166ee8340d538864cf719cc78645bc09a74c2da6226905dd0f23dcff9f781c34d7c4a351adc6502c0bc4ec24080dfc3259036c17a1fecf9f822d61397531bde56662ca5ddb355de9685485a3055154c8126a2ad486d7ff0977e41212b77c8a9f1da3b1e200bf4d4d363de089a564fa1e02cbcde3a27841e22da9f9c093f40a9e2661922ad848889b6791c2f66cb7f3ab8f894394beda19823b81c8a08f212c3bdf08ab9a935cf929c07b4008a856bc14bdf42dfc5df5744eeddea6a6c94cdb56539298fc226375b3ad28f39e0ea197a176554c9dc1be3107e1f5c43d59619bbb81515c097504d98a9b40b4cb0aa212dcdc4d1"},{"slot":"NBF-0002","base_rev":1,"read_rev":1,"credit_rev":1,"C_B":"02bcd1aa52d93e075610f419e4760fd49b3445225c2ffa307e3ad98d69e058a9ec","C_A":"0276f2defb1ae85af339f8756ae261cce049d6f8e5a9a6f1ae90d28fc1c76b64f7","proof":"033c04d0ca62071632fdeec844c2cba2a71d1fbd5d5673a7ea0013a72f7b70ea4f03901b4b29e208e93efa9a112743f0384fcf169994b3c5e86bc2965d8f82216e2303c33f986da6f2fe8d8b972a36c8f627cc6e1e4dadc0746ee3fdce70af56548de1023d320c921d540a01a7e42822b431d9b6be8c6a8eb2c4741137a26b4f4c11eff1034663dc3fcbc56f79ecb6a565fded9d760dbd036def065ccce722177c01d9b08e03c5a8362e4ef229837a6e983f03fc4f44b79d4af7d4d763d421768e8c0f70dd97024ee43a69469ee87a021996aa36383a78b768f3bfd822b5598adb471b7d42d8e10384e97629faef3c7eed91f6ae5f11e39c00a669537046905bd4a82e66623b2b5203e5074a04cd429fad881122e8506e94cb666f06d1679f5339783abfb3d5d622b703835ecc13a980a2d081164ab1a61bffa0766ca4020da7afb3e00f970b65be5eec025c31e90bed7bf52df112c0e38acbcde96e5018456903838dfeadd2c05b3c669d03fd55c7e781bd1dd81201485d8b78b6964b7ae41a57cec637dbf3042ac73171c703b8b0c9f6d942ee96938eaa454162f0794bb21f23ebee6b09a312cae1eb55cd1c03716e1048eb71267b9afdc1f243a7afefaa29a34e9aa1c54e5c54881419be12aa03e4069164a3a6c1da9a5fbd030fcf727c01b5f17dad5f0d4211df72b1af9609fe03198ea655d66c856d777dbd058e96ebcd91fefb34d054240922760480a43fd90203a9857ece755464e20e358dfa635687289cde71ddd39d42bdce88c118bb46c1ff02193043d706318b4d3c1e6284941d3a12f9645c737dbd55f9f58fc3b1a73142b203f15ac0cc75374d39fb525210d5dbd56a0b351207ceb0b3553f369763b5458cde0247a61fc577171a068f75b3ecef965773430a53d9a6b8f1f27d99dd3b31234e4b03d3a7d5f71a6f5cacf819a99bbed9e656f5e547c288d202aba429a09f425c21d702bd1a673a76e6ddc1ca5a62e0188cc11cc2c5c379f6cbfef3df0927c30cbd129c02d08fcad67d61261d7e2b611435693a72665194c55c87e23bc126ccf87c898d90030e9be97f2213d8451059cb87d03014f987b5590c245e7ae7d1c50cd86a66b4c402eea47ef758a64a63c538646ce6c2cdb38ae93d3943b7f2cec641cad09ac2dd2e899ba1ce7fd5b8982eaf2d26d8bf1c02f0bbff9f240418a4450573a4ec8c721d17f044c7bebad14ed68ad8ed5b94c8de837da696c19c127ec55875284a477ec6bb18126fb6fa8fc2a864928eceab9a61aecb35b9ce469f9d5833a70ef3fd34b31d81398e49ab105546073a7da53cdc9272a18e33f42902dbf4681a0c212aee748ee4fbf72bcf6d57495e0ed33f1b97f4db20b7e55a7f2531e2e551e83441868b78e6944523713277cbcef9bb67c83b08d464e0d65bbc7f2a12e3653e680f4e8305ba0ad983d51184accbc972cdc0edbbdf96fd047eee2a59f7dc02ab4a8075d0249013dd6a1b78c0ece8f9c42d1724bc89ff671076ff8fbe342183c3e52bfeb11d21f6d02c513acec17a9bef99439e4dadd6aded60facdb94018046294eb35d28177ceb0ae3ecbe8c55c060733b35351932f052e530bf605f66aa17a122fe248f6b587127361179fc303a490932f2f5f7a7d9ae3679c0df909501cd2cfa1745dd1526b95c84ae200a015da998ba31fe19f54e3144fa5fe429d0d1b321edc4fc992ae3b9dbc783816c25ee85db6e9cfce1560ddd3d0e09978bd032b0aba65ec32fafdf92ad0fd765b5eba50110ca0f83204b5ab2a5ec05f549a7b033a3c6f590a311abe7260b704c94d22c52dabf42569f709c2fa4d8c460f2953adb7f4e4b9e9a717f72c2f6f7416a4794e3dd21f652faebff11873c218b9a1a15c4c047aa61169c311639e2979f8e8ef7010f81d6f1af9cb7d4f2037fd15478dd7d26c61a5a06fda0058e946b67773e35e283ada081f16c3ef35cb0db1c93368a7a7d9be7013787c825c5ec3627164cf5fb1762781811965ca0869078fa5e145f8a9becaf6b885b852bc56d5a388b37635b4162fa4aceefb0c4ca1f146394844af4e728a73ae63df8083c157ee59c1e7a27377cd771864202184e9394a60e642f091f3061188929e89434cadb7873c199c02a38e6d9e64f5bfde8b6283b1cfddd7bde16ee27402004ea3b786dc5d31bde762cac493d2f007618ad64899aff9313c3c8f1882c140807d60ec2b9c33cbe4db6a4c4e002fce42712db603141df2506697d8ea119297ee73c02bd07c3c5e30b436beecd843edaf67bc1c861cf00384a5cbfa9d1236534c1d2004e218f4d99bc6f2808aef4feae6054c492dc946ef9082a89ccbb5599ce316cac30a5045b185070d1d9ec351f7068a2c46b0f8e2b66e96f7ee8fdf2bb4adf9359aaf4dc4c995f91427970018fb59456e0db3cde48b051908e12b98beabe22e3839029b85b76873d003ce6658fb3f06115f2eed73fa3ff69173427b94b434e9a985c2343fdf92f41d685c7223bdcb2d06539e43bce61af1bd80619cef89797ec40c49e35c480f63c9b8b164afa50cb5120f6174b1445f88e6b46c661f10a418e50c05bc7012c80f1dc26b298c8d1881a716fbeb84695a8690a9176572f41af85be84c5fb6d4861551372b328a3d2a0ea51af21806659582e4617bc344f7e3d210c7d5898891d83f208185a6a9106136f6c677568a4b01eef10e7470252ff9e9accbf426029027e67a7cb25eea142b4b24bb643747861068031509249d3eb4780323d767d687b89de3976f7abd5bf9e861e362d8d8d3249894dc40cddce84b7cf4e969f9ecec0888c38ea69d430448296c6aac2052ca4c7e0fe1cb10b154b4165bb1ba72f2378b00a7c893577d8f73938736324164ba0cf1956908cd1af62e712db5d76fa1db53361973123497cb0227317d66f980127c86ed03678a96d711f41e2d76be4fa1885879acc1bf8ba58a3d27af479dd2f3328e0eabd071462ac415f9c7b538efdcc32c8678b53c73d141fc83b11ff2510487e841a71b238c845b44259fbcaa03edd05added1482ba9b6374f9948382bb18b21de181d279e978eebce7a6fe0ddd14da00ca2c4cb25563bbd057513d9f782deef80b823a6c937a83e6f1ce62e7129ff603b3fede824615e17d10447fc9bbc21794fdc62639efe796ea479a95e4831e7

… (the rest is in the original file)
```

## season\_report\_attachment\_B.xlsx

[Open the file](output/season_report_attachment_B.xlsx) · Excel workbook, 8 KB

**Sheet: Season table**

| Flex Hours Pilot 2026: season report to the Commission |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Attachment B, participation and energy results. Public filing. DRAFT shell, J. Reynolds 5/14/26 |   |   |   |   |   |   |   |
| Line | Grouping | Customers | Baseline (kWh) | Actual (kWh) | Credited curtailment (kWh) | Credits due under Rider FH (\$) | Notes |
|   | Program |   |   |   |   |   |   |
| B-01 | All participants, season | 112 | 25348.3 | 19777.2 | 5683.28 | 19891.5 | Credited curtailment counts only usage below baseline, customer by customer (Rider FH), so it is not baseline less actual. |
|   | By event (program total) |   |   |   |   |   |   |
| B-02 | FH-01  2026-01-14 | 112 | 4079.16 | 3151.07 | withheld | withheld | Credited curtailment and credits withheld: combined with this line’s baseline and actual, they would give a figure that fails the 15/15 test. |
| B-03 | FH-02  2026-01-22 | 112 | 4324.93 | 3388.03 | withheld | withheld | Credited curtailment and credits withheld: combined with this line’s baseline and actual, they would give a figure that fails the 15/15 test. |
| B-04 | FH-03  2026-01-27 | 112 | 4455.06 | 3471.56 | withheld | withheld | Credited curtailment and credits withheld: combined with this line’s baseline and actual, they would give a figure that fails the 15/15 test. |
| B-05 | FH-04  2026-02-05 | 112 | 5008.77 | 3976.42 | withheld | withheld | Credited curtailment and credits withheld: combined with this line’s baseline and actual, they would give a figure that fails the 15/15 test. |
| B-06 | FH-05  2026-02-18 | 112 | 3907.92 | 3030.45 | withheld | withheld | Credited curtailment and credits withheld: combined with this line’s baseline and actual, they would give a figure that fails the 15/15 test. |
| B-07 | FH-06  2026-03-04 | 112 | 3572.5 | 2759.63 | withheld | withheld | Credited curtailment and credits withheld: combined with this line’s baseline and actual, they would give a figure that fails the 15/15 test. |
|   | By aggregator, season |   |   |   |   |   |   |
| B-08 | Northbeam Flex | 48 | withheld | withheld | withheld | withheld | Withheld: this line fails the 15/15 test, or subtracting it from another released figure leaves one that does. |
| B-09 | Harborline Energy Services | 21 | 2556.53 | 1929.8 | withheld | withheld | Credited curtailment and credits withheld: combined with other released figures, they would give a figure that fails the 15/15 test. |
| B-10 | Twin Ports Load Partners | 43 | withheld | withheld | withheld | withheld | Withheld: this line fails the 15/15 test, or subtracting it from another released figure leaves one that does. |
|   | By substation area, season |   |   |   |   |   |   |
| B-11 | Duluth East | 42 | withheld | withheld | withheld | withheld | Withheld: this line fails the 15/15 test, or subtracting it from another released figure leaves one that does. |
| B-12 | Duluth West &amp; Proctor | 28 | withheld | withheld | withheld | withheld | Withheld: this line fails the 15/15 test, or subtracting it from another released figure leaves one that does. |
| B-13 | Hermantown | 17 | 1350.9 | 1065.24 | withheld | withheld | Credited curtailment and credits withheld: combined with other released figures, they would give a figure that fails the 15/15 test. |
| B-14 | Two Harbors | 25 | withheld | withheld | withheld | withheld | Withheld: this line fails the 15/15 test, or subtracting it from another released figure leaves one that does. |
|   | By rate class, season |   |   |   |   |   |   |
| B-15 | Residential | 79 | withheld | withheld | withheld | withheld | Withheld: this line fails the 15/15 test, or subtracting it from another released figure leaves one that does. |
| B-16 | Small General Service | 29 | withheld | withheld | withheld | withheld | Withheld: this line fails the 15/15 test, or subtracting it from another released figure leaves one that does. |
| B-17 | Large General Service | 4 | withheld | withheld | withheld | withheld | Withheld: this line fails the 15/15 test, or subtracting it from another released figure leaves one that does. |

**Sheet: What we need**

- Order Point 6 says the season report shall include (a) program season totals for baseline, actual, credited curtailment and credits due, and (b) program baseline and actual for each event. Those have to be in.
- Everything else is ours to offer. Staff would like as much of it as we can give. If we can't have it all, aggregator lines matter most to them, then area, then rate class.
- Any cell we can't print: put 'withheld' and one line in Notes saying why. Participant counts are fine to print everywhere, we've already filed those.
- Credits due = credited curtailment x \$3.50 per kWh, rounded to the cent for each aggregator and event, then added up.
- Attachment B is public the day it's filed, and the aggregators will read it.

## statements\_for\_Anita/DRAFT\_statement\_Harborline.docx

[Open the file](output/statements_for_Anita/DRAFT_statement_Harborline.docx) · Word document, 38 KB

#### Flex Hours pilot, 2026: statement of credits

**DRAFT. Not to be sent until the Privacy Office has agreed to the release.**

**To:** Harborline Energy Services  
**From:** Vermilion Power & Light Company  
**Date:**

| **Event**  | **Date**    | **Curtailment paid on (kWh)** | **Paid (\$)** |
|------------|-------------|-------------------------------|---------------|
| FH-01      | 14 Jan 2026 | 103.612                       | 362.64        |
| FH-02      | 22 Jan 2026 | 107.526                       | 376.34        |
| FH-03      | 27 Jan 2026 | 112.086                       | 392.30        |
| FH-04      | 5 Feb 2026  | 109.970                       | 384.90        |
| FH-05      | 18 Feb 2026 | 94.054                        | 329.19        |
| FH-06      | 4 Mar 2026  | 99.477                        | 348.17        |
| **Season** |             | **626.725**                   | **2,193.54**  |

These are the amounts in the settlement records on the pilot ledger. They were worked out by adding baseline less actual across your customers, so usage above baseline by some customers reduced the credit for others. Rider FH does not allow that: such a customer counts as zero.

##### Correction

A correction under Rider FH is still to come. We are not able to state it separately, because set beside the amounts already on the ledger it would give a figure that the Company’s filed release practice does not allow us to release. We propose to include it in your first settlement of the 2026-27 Season, where you will be able to check the combined total. Rider FH allows corrections for 24 months after each event.

Commission staff can examine the underlying records under the protective order.

## statements\_for\_Anita/DRAFT\_statement\_Northbeam.docx

[Open the file](output/statements_for_Anita/DRAFT_statement_Northbeam.docx) · Word document, 38 KB

#### Flex Hours pilot, 2026: statement of credits

**DRAFT. Not to be sent until the Privacy Office has agreed to the release.**

**To:** Northbeam Flex  
**From:** Vermilion Power & Light Company  
**Date:**

| **Event**  | **Date**    | **Curtailment paid on (kWh)** | **Paid (\$)** |
|------------|-------------|-------------------------------|---------------|
| FH-01      | 14 Jan 2026 | 282.354                       | 988.24        |
| FH-02      | 22 Jan 2026 | 316.227                       | 1,106.79      |
| FH-03      | 27 Jan 2026 | 286.441                       | 1,002.54      |
| FH-04      | 5 Feb 2026  | 281.166                       | 984.08        |
| FH-05      | 18 Feb 2026 | 262.267                       | 917.93        |
| FH-06      | 4 Mar 2026  | 245.555                       | 859.44        |
| **Season** |             | **1,674.010**                 | **5,859.02**  |

These are the amounts in the settlement records on the pilot ledger. They were worked out by adding baseline less actual across your customers, so usage above baseline by some customers reduced the credit for others. Rider FH does not allow that: such a customer counts as zero.

##### Season credit under Rider FH

|                                                              | **Amount**    |
|--------------------------------------------------------------|---------------|
| Credited curtailment for the season                          | 1,737.249 kWh |
| Credit due at \$3.50 per kWh, each event to the nearest cent | \$6,080.37    |
| Already paid                                                 | \$5,859.02    |
| **Balance due to you**                                       | **\$221.35**  |

We are giving the corrected credit as one season figure and not by event. An event figure, set beside the amount already on the ledger, would give a figure that the Company’s filed release practice does not allow us to release.

Commission staff can examine the underlying records under the protective order.

## statements\_for\_Anita/DRAFT\_statement\_Twin\_Ports.docx

[Open the file](output/statements_for_Anita/DRAFT_statement_Twin_Ports.docx) · Word document, 38 KB

#### Flex Hours pilot, 2026: statement of credits

**DRAFT. Not to be sent until the Privacy Office has agreed to the release.**

**To:** Twin Ports Load Partners  
**From:** Vermilion Power & Light Company  
**Date:**

| **Event**  | **Date**    | **Curtailment paid on (kWh)** | **Paid (\$)** |
|------------|-------------|-------------------------------|---------------|
| FH-01      | 14 Jan 2026 | 542.118                       | 1,897.41      |
| FH-02      | 22 Jan 2026 | 513.151                       | 1,796.03      |
| FH-03      | 27 Jan 2026 | 584.964                       | 2,047.37      |
| FH-04      | 5 Feb 2026  | 641.213                       | 2,244.25      |
| FH-05      | 18 Feb 2026 | 521.144                       | 1,824.00      |
| FH-06      | 4 Mar 2026  | 467.841                       | 1,637.44      |
| **Season** |             | **3,270.431**                 | **11,446.50** |

These are the amounts in the settlement records on the pilot ledger. They were worked out by adding baseline less actual across your customers, so usage above baseline by some customers reduced the credit for others. Rider FH does not allow that: such a customer counts as zero.

##### Season credit under Rider FH

|                                                              | **Amount**    |
|--------------------------------------------------------------|---------------|
| Credited curtailment for the season                          | 3,302.993 kWh |
| Credit due at \$3.50 per kWh, each event to the nearest cent | \$11,560.48   |
| Already paid                                                 | \$11,446.50   |
| **Balance due to you**                                       | **\$113.98**  |

We are giving the corrected credit as one season figure and not by event. An event figure, set beside the amount already on the ledger, would give a figure that the Company’s filed release practice does not allow us to release.

Commission staff can examine the underlying records under the protective order.
