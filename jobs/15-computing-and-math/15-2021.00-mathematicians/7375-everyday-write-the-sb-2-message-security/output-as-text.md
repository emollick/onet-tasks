# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PG-2026-014\_RevA\_SB-2\_Message\_Security\_Specification.docx

[Open the file](output/PG-2026-014_RevA_SB-2_Message_Security_Specification.docx) · Word document, 310 KB

| **Document**    | PG-2026-014, Revision A, 12 June 2026. Issued for review.                                                   |
|-----------------|-------------------------------------------------------------------------------------------------------------|
| **Prepared by** | Andre Sandoval, Pryor Gap Radio Works LLC, Billings, Montana                                                |
| **Answers**     | SDN-TR-04 version 1.2, Message security requirements (called TR-04 here)                                    |
| **Builds on**   | PG-2025-031 Revision D, Air Interface Description; AM-20 Programmer's Reference 3.1, sections 2, 4, 5 and 7 |
| **Goes with**   | PG-2026-014_RevA_test_vectors.json                                                                          |
| **Approved**    |                                                                                                             |

Table 1. Answers to TR-04, R1 to R12

**Contents**

[1 The scheme in short 1](#the-scheme-in-short)

[2 How each requirement is met 2](#how-each-requirement-is-met)

[3 Keys, key slots and counters 3](#keys-key-slots-and-counters)

[4 Message format 6](#message-format)

[5 Sending and receiving 7](#sending-and-receiving)

[6 Key messages 9](#key-messages)

[7 Power-up and key check 11](#power-up-and-key-check)

[8 Key procedures 13](#key-procedures)

[9 The arithmetic 15](#the-arithmetic)

[10 Constants 18](#constants)

[11 Design choices 19](#design-choices)

[12 Limits and open points 19](#limits-and-open-points)

[Appendix A: worked example 21](#appendix-a-worked-example)

**Where to look.** For the review against TR-04, read sections 1, 2, 9, 11 and 12. For the firmware, sections 3 to 8 and 10 are the instructions; Appendix A works one message and one key message through by hand.

| **Rev** | **Date**   | **Change**                                               |
|---------|------------|----------------------------------------------------------|
| A       | 2026-06-12 | First issue, for review by the MYSDN Technical Committee |

Table 2. Keys

#### The scheme in short

- **One algorithm for messages.** Every message is encrypted and authenticated with AES-256-CCM in the AM-20, with an 8-byte tag. This adds 13 bytes: key number 1, message count 4, tag 8. The longest S body is 19 bytes, and 19 + 13 = 32, so it fills the S frame exactly. No message needs a larger frame than in the pilot.

- **Nothing about the content shows.** The body is filled out to the full length of its frame size before it is encrypted. The type code is inside.

- **A message count that never repeats.** Each unit numbers everything it sends with one 32-bit count. The count is reserved 4,096 at a time in an AM-20 counter that only goes up, so a pulled battery can skip numbers but never reuse one.

- **Old recordings are refused.** A receiver takes a message only if it is at most 118 seconds old by its own clock, and only once.

- **Net keys are random and travel double-wrapped.** The console makes them in its AM-20 and sends them to one terminal at a time, under two keys that only that terminal and its consoles hold. A lost terminal is left out of the next round and cannot read what the others are sent.

- **One message carries both keys.** The home key and the regional key fit together in one M frame. That is what brings the largest net, three attempts per terminal included, inside 2 hours and 10% of the slots.

(picture: Frame layout: link header 6 bytes, key number 1, message count 4, ciphertext 19, 99 or 195, tag 8, CRC 2)

Figure 1. How a message sits in a frame

**Words used.** A unit is a terminal or a console. A net key is the key shared by all units of a home net, or by everyone for the regional net. The key console is the one console of a net that makes and hands out keys at a given time. In effect means the key is the one to send with. All multi-byte numbers are big-endian: the high byte goes first. \|\| means "followed by". Slots on the air are called slots; slots in the AM-20 are called key slots.

#### How each requirement is met

| **No.** | **How it is met**                                                                                                                                                                                                                                                       | **Figures**                                                                                                                                         | **Section**   |
|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|---------------|
| **R1**  | AES-256-CCM for messages, AES-256 key wrap (KW) for keys in transit, SP 800-108 KDF with HMAC-SHA-256 and a 256-bit key, and the module's CTR_DRBG. All run in the AM-20, validated to FIPS 140-3 at overall Level 2, in its approved mode.                             | All keys are 256 bits.                                                                                                                              | 3, 4          |
| **R2**  | The whole body, type code included, is encrypted after filling to a fixed length. All S messages have 19 encrypted bytes, whatever they are. In clear: link header, key number, message count. What the link header itself gives away is set out in section 12.1.       | S 19, M 99, L 195 encrypted bytes, always                                                                                                           | 4.2, 12.1     |
| **R3**  | The tag covers the body, net ID, source ID, destination ID, protocol version, key number and count. The hop count is left out because repeaters change it. Each frame is checked under one key only, so each frame is one guess.                                        | 12.5 × 86,400 × 100 = 1.08 × 10⁸ tries; chance 5.9 × 10⁻¹², 171 times better than 10⁻⁹                                                              | 9.1           |
| **R4**  | The creation time is under the tag. A receiver refuses a message more than 118 s old by its clock, and keeps a list of every message accepted in the last 120 s. The limit is 118 s, not 120, because the two clocks can differ by 1 s and times are whole seconds.     | Longest normal delay 103.6 s, limit 118 s. List 30,720 bytes of the 64 kB                                                                           | 5.2, 9.3      |
| **R5**  | Security adds 13 bytes. The longest bodies still fit: S 19 + 13 = 32, M 96 + 13 = 109 of 112, L 170 + 13 = 183 of 208.                                                                                                                                                  | No type changes frame size                                                                                                                          | 4.1           |
| **R6**  | A count is used only after the AM-20 has stored a higher one. After any restart the unit starts a fresh block, so no count, and so no nonce, is used twice under any key. New keys are loaded before they are announced as held; each step can be cut off and repeated. | Block of 4,096 counts                                                                                                                               | 3.4, 5.1, 6.5 |
| **R7**  | Both the wear of the AM-20 counters and the numbers used were worked out for 10 years at twice the busiest load and the worst restart day seen, every day.                                                                                                              | Terminal 42,440 and console 53,606 of 100,000 advances; 4.0% and 5.1% of the 2³² counts                                                             | 9.2, 9.6      |
| **R8**  | Each home net has its own random net key and its own master key. Nothing in one can be computed from another. Every terminal also holds the regional key. A net key is used only on its own net's channel.                                                              | Separate 256-bit keys                                                                                                                               | 3             |
| **R9**  | Change at 16:00 UTC on the first Monday of January, April, July and October. A key then lasts 84, 91 or 98 days. Units refuse to use a key after 100 days. A terminal that was off checks its keys when it is switched on and is sent the current ones.                 | 98 days + 2 min at most in normal running                                                                                                           | 7, 8.4, 9.4   |
| **R10** | The lost terminal is struck off at the key console. New home and regional keys go to each other terminal under that terminal's own keys. The time includes repeater copies and acknowledgements.                                                                        | Largest net: 166 units × 3 × 16 = 7,968 slots, 8.9% of the slots in 2 h. Sending takes 109.6 min; the key takes effect 112 min after sending starts | 8.5, 9.5      |
| **R11** | The officer loads two unit keys by cable. Both are derived from the net's master key, the unit ID and the issue number, so each load gives new keys. The key console keeps the issue number.                                                                            | Issue number 1 byte, 1 to 255                                                                                                                       | 3.2, 8.1      |
| **R12** | Keys are made, derived, wrapped and unwrapped inside the AM-20. A net key on the air is wrapped with AES-KW before the message is encrypted, so that decrypting the message gives the processor a wrapped key and never a clear one.                                    | 40-byte wrapped key, unwrapped straight into a key slot                                                                                             | 3.3, 6.1      |

Table 3. KDF input

#### Keys, key slots and counters

##### The keys

(picture: Net master key gives unit keys through the KDF; unit keys protect KEY messages; net keys are carried wrapped in KEY messages and protect ordinary messages)

Figure 2. Where the keys come from and what they protect

| **Key**                          | **Made by**                                     | **Held by**                                  | **Used for**                    | **Life**                    |
|----------------------------------|-------------------------------------------------|----------------------------------------------|---------------------------------|-----------------------------|
| Net master key, one per home net | AM-20 RNG at first set-up                       | Consoles of that net, by cable               | Deriving unit keys only         | Service life (section 12.2) |
| Unit wrap key                    | KDF from master key                             | Its terminal; consoles derive it when needed | AES-KW on net keys              | One issue, about a year     |
| Unit message key                 | KDF from master key                             | Its terminal; consoles derive it when needed | AES-CCM with key number 0       | One issue, about a year     |
| Home net key                     | AM-20 RNG at the key console                    | All units of the net                         | AES-CCM on the home channel     | One quarter or less         |
| Regional net key                 | AM-20 RNG at the Yellowstone Valley key console | All units                                    | AES-CCM on the regional channel | One quarter or less         |

Table 4. Key slots

**Key numbers.** Net keys of each net are numbered 1 to 255, going up with every new key and never starting again. Number 0 on the air means "unit message key". The expected use in 10 years is 86 numbers (section 9.6).

##### Unit keys

Each unit key is one call of the AM-20 KDF, PRF HMAC-SHA-256, keyed with the net master key, output 32 bytes straight into a key slot. The PRF input is 21 bytes:

[TABLE]

Table 5. AM-20 counters, the same in terminals and consoles

A console has unit keys too, for key messages between consoles of the same net. They use the console's own unit ID and issue number 0, and any console of the net can derive them.

##### What goes in each key slot

| **Key slot** | **Terminal**               | **Use** | **Console**                    | **Use** |
|--------------|----------------------------|---------|--------------------------------|---------|
| 0            | Home net key, odd numbers  | DATA    | Home net key, odd numbers      | DATA    |
| 1            | Home net key, even numbers | DATA    | Home net key, even numbers     | DATA    |
| 2            | Regional key, odd numbers  | DATA    | Regional key, odd numbers      | DATA    |
| 3            | Regional key, even numbers | DATA    | Regional key, even numbers     | DATA    |
| 4            | Unit wrap key              | WRAP    | Net master key                 | DERIVE  |
| 5            | Unit message key           | DATA    | Working slot: unit wrap key    | WRAP    |
| 6            | Empty                      | \-      | Working slot: unit message key | DATA    |
| 7            | Empty                      | \-      | Kept for procedure SDN-PR-07   | WRAP    |

Table 6. Information field, protocol version 2

A key with number n always goes in the odd or the even slot of its net. The next key therefore never lands on the one in effect, and the slot of a key can be found from its number alone. The console derives the keys of the terminal it is talking to into slots 5 and 6, one terminal at a time. It skips the KDF if the right keys are already there.

##### What goes in each AM-20 counter

| **Counter** | **Holds**                                                                                                                                                      | **Advanced**                                                                |
|-------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------|
| 0           | End of the reserved block of message counts                                                                                                                    | By 4,096 when the block is used up, or at the first message after a restart |
| 1           | Home key state: 2n + e. n is the number of the newest home key loaded. e = 0: the other slot may still hold the old key. e = 1: the other slot has been erased | When a new key is loaded, and when the old one is erased                    |
| 2           | Regional key state, the same way                                                                                                                               | The same way                                                                |
| 3           | Check day: the last day on which the unit was told its keys are current, as whole days since 2026-01-01 UTC. That is floor(Unix time / 86,400) - 20,454        | At most once a day (section 7.2)                                            |

Table 7. Associated data

A value of 0 in counter 1 or 2 means no key has been loaded yet.

##### What is stored outside the AM-20

- **Terminal:** its unit ID and home net ID. The shop writes them during the cable load. Nothing else is written outside the AM-20 in normal running.

- **Console:** its unit ID and net ID; whether it is the key console; the **register**, with issue number, state (1 in service, 2 lost, 3 withdrawn) and time of last change for each terminal; and the **key record**, with number and takes-effect time of each key it holds. These are written only when an officer or dispatcher does something: a load, a loss, a key change. They hold no secrets, and message counts do not depend on them.

PG-2025-031 section 8 allows writing only to the AM-20 in normal running. I take the register and key record to be outside that rule, since R11 already asks the console to keep the issue numbers (section 12.2).

#### Message format

##### Information field

| **Field**     | **Length**    | **S: bytes** | **M: bytes** | **L: bytes** | **Content**                                              |
|---------------|---------------|--------------|--------------|--------------|----------------------------------------------------------|
| Key number    | 1             | 0            | 0            | 0            | Net key number 1-255, or 0 for a unit message key. Clear |
| Message count | 4             | 1-4          | 1-4          | 1-4          | Sender's count, high byte first. Clear                   |
| Ciphertext    | 19 / 99 / 195 | 5-23         | 5-103        | 5-199        | Encrypted plaintext, same length                         |
| Tag           | 8             | 24-31        | 104-111      | 200-207      | CCM tag, in the order the AM-20 returns it               |

Table 8. Nonce, 7 bytes

The first 5 bytes are called the security header. Protocol version is 2. A production unit never sends version 1 and throws away any version 1 frame, so nobody can talk a unit back into clear messages.

##### Plaintext

Plaintext = body \|\| 0x00 fill, to exactly 19, 99 or 195 bytes for S, M or L. Always encrypt the full length. No length field is needed: each type has a fixed length or carries its own text length.

##### Associated data

11 bytes, the same for all frame sizes: the first 11 bytes of the frame with the hop count set to 0.

| **Byte** | **Field**                      | **Value**                            |
|----------|--------------------------------|--------------------------------------|
| 0        | Protocol version and hop count | Link header byte 0 AND 0xF0, so 0x20 |
| 1        | Net ID                         | Link header byte 1                   |
| 2-3      | Source ID                      | Link header bytes 2-3                |
| 4-5      | Destination ID                 | Link header bytes 4-5                |
| 6        | Key number                     | Information field byte 0             |
| 7-10     | Message count                  | Information field bytes 1-4          |

Table 9. Sender's steps

##### Nonce

| **Byte** | **Field**     | **Value**                   |
|----------|---------------|-----------------------------|
| 0        | Scheme        | 0x02, fixed                 |
| 1-2      | Source ID     | Link header bytes 2-3       |
| 3-6      | Message count | Information field bytes 1-4 |

Table 10. Receiver's steps

Two messages under one key have the same nonce only if the same unit uses the same count twice. Unit IDs are never reused, and each unit has one count for both nets and all keys. The nonce is not sent: the receiver builds it from the frame.

##### CCM call

AES-256-CCM with nonce 7 bytes, associated data 11 bytes, plaintext 19, 99 or 195 bytes and tag 8 bytes. Formatting is as in SP 800-38C Appendix A, which the AM-20 does itself. With these lengths the first block B0 is 5F \|\| nonce \|\| plaintext length as 8 bytes. This is only of use when checking against other software.

#### Sending and receiving

##### Sender

The unit keeps two 32-bit numbers in RAM, NEXT and LIMIT. Both are 0 after a restart.

| **Step** | **Action**                                                                                                                                                                                                                                                                    |
|----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **S1**   | Check that the unit has GPS time. For a net key, also check that the keys are confirmed (section 7) and that the key is not past its takes-effect time + 100 days. If not, do not send. The one exception is CHK, which goes out before the keys are confirmed (section 7.2). |
| **S2**   | Pick the key in effect for the net: of the keys held, the one with the latest takes-effect time that is not later than now. For CHK, use the newest home key. For KEY, KAK, KRQ and REG, use the unit message key and key number 0.                                           |
| **S3**   | Build the body. Set the creation time to now. Pick the frame size from section 5.3 and fill with 0x00 to 19, 99 or 195 bytes.                                                                                                                                                 |
| **S4**   | If NEXT = LIMIT, call CTR_ADVANCE(0, 4096). When it returns value V, set LIMIT = V and NEXT = V - 4096. If it is refused or gives an error, do not send; raise an alarm. Then count = NEXT, and NEXT = NEXT + 1. Do this before encrypting.                                   |
| **S5**   | Build the link header (hop count 3), the security header, the associated data and the nonce.                                                                                                                                                                                  |
| **S6**   | Encrypt. Information field = security header \|\| ciphertext \|\| tag.                                                                                                                                                                                                        |
| **S7**   | Start sending within 10 s of the creation time. If the channel stays busy longer, throw the frame away and go back to S1.                                                                                                                                                     |

Table 11. What is accepted

- A count is used once, even if the frame was never sent. Never encrypt again with a count already taken.

- A retry is a new message: new creation time, new count, steps S1 to S7 again.

- A restart loses NEXT and LIMIT, so the first message afterwards takes a new block by itself. The rest of the old block is skipped. A unit that keeps restarting without getting as far as sending does not wear the counter.

##### Receiver

Do the steps in this order. At the first failure, throw the frame away without reply and without showing it, and add 1 to a fault count for that step in RAM.

[TABLE]

Table 12. RAM

When a console sends to a terminal under key number 0, it uses that terminal's unit keys. In every other case the unit keys are those of the sender. All consoles of a net can derive all unit keys of the net.

##### Types, keys and frame sizes

| **Type**                                         | **Key number**  | **Frame** | **From and to**                                               |
|--------------------------------------------------|-----------------|-----------|---------------------------------------------------------------|
| 0x01-0x04 POS, STA, EMG, ACK                     | 1-255           | S         | Any unit, any destination                                     |
| 0x05 ASG, 0x06 QRY, 0x08 TXS                     | 1-255           | M         | As PG-2025-031                                                |
| 0x07 RTN, 0x09 TXL                               | 1-255           | L         | As PG-2025-031                                                |
| 0x20 KEY                                         | 0               | M         | Key console to one unit                                       |
| 0x21 KAK                                         | 0               | S         | Unit to the console that sent KEY or REG                      |
| 0x22 KRQ                                         | 0               | S         | Unit to 0xFFFF                                                |
| 0x23 REG                                         | 0               | S         | Console to one console                                        |
| 0x24 CHK                                         | 1-255, home net | S         | Unit to 0xFFFF                                                |
| 0x25 CUR                                         | 1-255, home net | S         | Key console to one unit                                       |
| 0x03 EMG, 0x04 ACK before the keys are confirmed | 0               | S         | Terminal to 0xFFFF; key console to the terminal (section 7.3) |

Table 13. KEY body, 97 bytes, frame M

##### What is kept in RAM, and when it goes

| **Item**                                              | **Size**                                                                      | **Thrown away**                                                                  |
|-------------------------------------------------------|-------------------------------------------------------------------------------|----------------------------------------------------------------------------------|
| NEXT, LIMIT                                           | 8 bytes                                                                       | Restart                                                                          |
| Duplicate list, one for each channel                  | 1,536 entries of 10 bytes (source 2, count 4, time accepted 4) = 15,360 bytes | Entry: 120 s after it was accepted. All: restart                                 |
| Key table: number and takes-effect time for slots 0-3 | 20 bytes                                                                      | Restart. Rebuilt in section 7                                                    |
| Keys confirmed, yes or no                             | 1 byte                                                                        | Restart                                                                          |
| Plaintext of a frame                                  | Up to 195 bytes                                                               | As soon as the message is handed on. Plaintext of key messages at once after use |

Table 14. KAK body, 13 bytes, frame S

#### Key messages

Byte 0 is the type code and bytes 1-4 the creation time, as in all bodies. They go through the sender's and receiver's steps like any message.

##### KEY, type 0x20: deliver one or two net keys

| **Byte** | **Length** | **Field**                                                    |
|----------|------------|--------------------------------------------------------------|
| 0        | 1          | 0x20                                                         |
| 1-4      | 4          | Creation time                                                |
| 5        | 1          | Entry A: net ID (own home net, or 7)                         |
| 6        | 1          | Entry A: key number n                                        |
| 7-10     | 4          | Entry A: takes-effect time, unsigned Unix time, UTC          |
| 11-50    | 40         | Entry A: net key wrapped with AES-KW under the unit wrap key |
| 51-96    | 46         | Entry B, the same layout. All 0x00 if there is none          |

Table 15. KRQ body, 8 bytes, frame S

The console wraps from slot 0-3 under slot 5, then encrypts the body with slot 6. If there are two entries, the home key goes first.

##### KAK, type 0x21: acknowledge KEY or REG

| **Byte** | **Length** | **Field**                                          |
|----------|------------|----------------------------------------------------|
| 0        | 1          | 0x21                                               |
| 1-4      | 4          | Creation time                                      |
| 5-8      | 4          | Message count of the KEY or REG being acknowledged |
| 9        | 1          | Result for entry A (for REG: 1 = stored)           |
| 10       | 1          | Result for entry B                                 |
| 11       | 1          | Newest home key number now held                    |
| 12       | 1          | Newest regional key number now held                |

Table 16. REG, CHK and CUR bodies

Results: 0 no entry, 1 loaded, 2 already held, 3 unwrap failed, 4 refused. "Newest number" is counter 1 or 2 divided by 2, rounded down.

##### KRQ, type 0x22: ask for the current keys

| **Byte** | **Length** | **Field**                                                                              |
|----------|------------|----------------------------------------------------------------------------------------|
| 0        | 1          | 0x22                                                                                   |
| 1-4      | 4          | Creation time                                                                          |
| 5        | 1          | Reason: 1 switched on, 2 unknown key number heard, 3 regular check, 4 repeated request |
| 6        | 1          | Newest home key number held                                                            |
| 7        | 1          | Newest regional key number held                                                        |

Table 17. Loading a key

##### REG, CHK and CUR, types 0x23 to 0x25

[TABLE]

Table 18. Life of a net key of number n

REG keeps the registers of a net's consoles the same, so that any of them can take over. CHK and CUR are the cheap way to ask "are my keys current?"; they go under the home net key and look like any other S message.

##### What a unit does with a KEY

For each entry, A first:

| **Step** | **Action**                                                                                                                                                             |
|----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **K1**   | The net ID must be the unit's home net or 7, and n must be 1 to 255. If not: result 4. Net ID 0 is an empty entry: result 0.                                           |
| **K2**   | Key slot p: home 0 if n is odd, 1 if even; regional 2 if odd, 3 if even.                                                                                               |
| **K3**   | If the key table says slot p holds number n: store the takes-effect time. Result 2.                                                                                    |
| **K4**   | If the key table says slot p holds a higher number: result 4.                                                                                                          |
| **K5**   | UNWRAP with slot 4 into slot p, use DATA. On an error: mark slot p as unknown in the key table. Result 3. If good: write n and the takes-effect time in the key table. |
| **K6**   | If n is higher than the newest number (counter divided by 2): CTR_ADVANCE the counter of that net to 2n. Wait until it returns. Result 1.                              |

Table 19. Key check

Then send one KAK for both entries. If power fails between K5 and K6, the counter still shows the old number. The unit then asks for its keys at power-up and K5 and K6 are done again. A repeated KEY does no harm. A console receiving a KEY from the key console does the same, with the sending console's unit wrap key in slot 5.

##### When a key takes effect and when the old one goes

| **Time**                | **Action**                                                                                                |
|-------------------------|-----------------------------------------------------------------------------------------------------------|
| **From loading**        | The new key is pending. Accept messages under either key; send with the one in effect.                    |
| **Takes-effect time T** | Send with the new key. Still accept messages under the old one.                                           |
| **T + 120 s**           | ERASE the slot of the old key. When it returns, CTR_ADVANCE the state counter by 1, to 2n + 1.            |
| **T + 100 days**        | Stop sending and accepting under the key, whatever has happened. Raise an alarm from T + 98 days + 120 s. |

Table 20. Making a key

120 s is enough: the last message under the old key is made by T + 1 s on the receiver's clock and is too old to accept after 118 s more. Do the T + 120 s step only when the key in effect is the newest one and the counter is even.

#### Power-up and key check

A terminal that was off may hold a key the rest of the net has dropped, perhaps because another terminal was stolen. So after power-up, net keys are not used in either direction until they are **confirmed**. With a console in reach this takes a second or two.

##### When to check

- At power-up, as soon as there is GPS time, after a random wait of 0 to 5 s.

- When a frame arrives with a net key number the unit does not hold (step R2), after a random wait of 0 to 60 s, and at most once an hour. The first such check in 24 hours skips CHK and goes straight to KRQ. Anyone can send a frame with a false number, hence the limits.

- 11 to 13 hours after the last successful check, at a random moment. This finds a unit that was out of coverage during a change.

##### The key check

| **Step** | **Action**                                                                                                                                                                                                                                                                                                        |
|----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **C1**   | **Power-up only.** Set NEXT, LIMIT and the duplicate lists to zero. Read counters 1, 2 and 3. In the key table, the slot of the newest number holds that number, takes-effect time unknown. The other slot of the net is empty if e = 1, unknown if e = 0. An unknown slot is not used.                           |
| **C2**   | Let M be the day number of the latest scheduled change that has passed (16:00 UTC, first Monday of January, April, July or October). If counters 1 and 2 are both odd and counter 3 is greater than M, send CHK (unless section 7.1 says to skip it) under the newest home key and wait 15 s. Otherwise go to C4. |
| **C3**   | CUR arrives from a console, with both numbers equal to the newest held, and takes-effect times not in the future and less than 100 days ago: store the times. The keys are confirmed. Go to C6. If a number differs, go to C4.                                                                                    |
| **C4**   | Send KRQ and wait 15 s for a KEY. Try again if there is none, until three messages (CHK and KRQ together) have been sent.                                                                                                                                                                                         |
| **C5**   | A KEY arrives whose home and regional entries are both in effect already: load it as in section 6.5. With results 1 or 2 for both, the keys are confirmed. If a change is under way, a second KEY with the pending keys follows.                                                                                  |
| **C6**   | If both takes-effect times are at or after the latest scheduled change, and counter 3 is less than today's day number, advance counter 3 to today.                                                                                                                                                                |
| **C7**   | **No answer to three messages:** send KRQ with reason 4 every 15 min, give or take a random 5 min, until it is answered. A running terminal that was already confirmed carries on. A terminal just switched on goes to section 7.3.                                                                               |

Table 21. After a report

**What the key console answers.** To CHK from a unit in service: CUR under the home key in effect. To KRQ from a terminal in service, or from a console: a KEY with the home and regional keys in effect; then, if a change is pending, a second KEY with the pending keys once the first is acknowledged. If no KAK comes in 15 s it sends again, three times in all. It does not answer a terminal that is marked lost or withdrawn. Consoles that are not the key console do not answer; they make the key check themselves at power-up.

##### Switched on with no console in reach

- If counter 3 is greater than M (see C2), the terminal uses its newest home and regional keys, both ways, as if they were in effect. It stops when a key check succeeds or at the next scheduled change, whichever comes first. This keeps a net talking when its only console is down. The keys are then less than 100 days old.

- If not, the terminal does not use its net keys. It shows "NO CURRENT KEYS" and keeps asking.

- **Emergency button before the keys are confirmed:** send EMG at once on the home channel under the unit message key (key number 0) to 0xFFFF. The key console acknowledges with ACK under the same key; try three times, 10 s apart. Send it again under the net key as soon as the keys are confirmed. Every console of the net shows it.

##### Console power-up

The key console reads its counters, key record and register, waits for GPS time and carries on; its own record takes the place of the key check. If a key change was under way, it starts again at the top of the list with the same key and the same takes-effect time. Units that already have the key answer "already held". If the key record does not match counters 1 and 2, it sends no keys until it has been put right from another console or by the key officer.

#### Key procedures

##### Cable loads: first issue and annual service

- **Master key.** With a key officer logged in, one console makes the net master key with its RNG directly into slot 4, use DERIVE. It goes by fill cable to the other consoles of the net and to a spare AM-20 kept in the safe. Without that spare, losing the only console of a net would mean a cable visit for every terminal on it.

- **Terminal.** At the key console the officer raises the issue number in the register by 1 and marks the terminal in service. The console derives the two unit keys into slots 5 and 6 and fills them into slots 4 (WRAP) and 5 (DATA) of the terminal. The shop writes the unit ID and home net ID. If the load is interrupted, do it again with the same issue number.

- **Check on the bench.** Before the cable comes off, switch the terminal on. It must send KRQ and get its net keys over the air. Net keys are never loaded by cable.

- The key console then sends REG to the other consoles.

##### Making a new net key

Done by the key console of the home net; for the regional key, by the key console at Yellowstone Valley.

| **Step** | **Action**                                                                                                                                                                                                                |

… (the rest is in the original file)

## PG-2026-014\_RevA\_test\_vectors.json

[Open the file](output/PG-2026-014_RevA_test_vectors.json) · JSON data, 27 KB

```
{
  "document": "Test vectors for PG-2026-014 Revision A, SB-2 Message Security Specification",
  "date": "2026-06-12",
  "warning": "BENCH KEYS ONLY. Never load into a fielded terminal or console.",
  "notes": [
    "All multi-byte numbers are big-endian. All *_hex values are lower-case hex, first byte on air first.",
    "frame_hex is the 6-byte link header followed by the information field. The CRC-16 is not included.",
    "information_field = security header (key number 1 byte, message count 4 bytes) || ciphertext || tag (8 bytes).",
    "plaintext_hex is the body filled with 0x00 to 19 (S), 99 (M) or 195 (L) bytes, as it goes into AES-256-CCM.",
    "ccm_first_block_b0_hex is the block B0 of SP 800-38C Appendix A. The AM-20 makes it; it is given for bench checks only.",
    "Steps R1 to R6 are the receiver steps of the specification.",
    "receiver gives the state and clock assumed for the expected result; the bench inputs do not state them, except the 4 seconds in TV-10.",
    "cases holds the ten bench cases. extra_cases holds seven more, for key messages and the age limit, that were not in the bench inputs."
  ],
  "derived_keys_terminal_0x012C_issue_1": {
    "kdf": "SP 800-108 counter mode, HMAC-SHA-256, keyed with net1_master_key; see PG-2026-014 section 3.2",
    "unit_wrap_key": {
      "kdf_input_hex": "000000015342322d575241500001012c0100000100",
      "key_hex": "b3f426373179a53bdf1a52fb6d714c988f007fbeeb4384c005865dc58877c641"
    },
    "unit_message_key": {
      "kdf_input_hex": "000000015342322d4b4d53470001012c0100000100",
      "key_hex": "fd4253202041197280b26248f47d628e278ed25ba9faab973478bccdaa09057e"
    }
  },
  "cases": [
    {
      "id": "TV-01",
      "what": "Position report, everyone on home net",
      "link_header_hex": "2301012cffff",
      "frame_size": "S",
      "key": "net1_net_key",
      "key_number": 5,
      "sender_message_count": 70412,
      "derived_keys": null,
      "body_hex": "016a282b6a1b49fa28bf541b6803b73671029b",
      "security_header_hex": "050001130c",
      "associated_data_hex": "2001012cffff050001130c",
      "nonce_hex": "02012c0001130c",
      "ccm_first_block_b0_hex": "5f02012c0001130c0000000000000013",
      "plaintext_hex": "016a282b6a1b49fa28bf541b6803b73671029b",
      "ciphertext_hex": "545c81a3800a147561e4ce82445c2aa8d99cc9",
      "tag_hex": "1fff41e18f0b82bf",
      "information_field_hex": "050001130c545c81a3800a147561e4ce82445c2aa8d99cc91fff41e18f0b82bf",
      "frame_hex": "2301012cffff050001130c545c81a3800a147561e4ce82445c2aa8d99cc91fff41e18f0b82bf",
      "receiver": {
        "state": "Unit 0x0130, key 5 loaded for net 1, message not heard before",
        "clock_unix": 1781017451,
        "clock_utc": "2026-06-09T15:04:11Z"
      },
      "expect": "accept",
      "rejected_at_step": null
    },
    {
      "id": "TV-02",
      "what": "Status change to console",
      "link_header_hex": "2301012cf011",
      "frame_size": "S",
      "key": "net1_net_key",
      "key_number": 5,
      "sender_message_count": 70413,
      "derived_keys": null,
      "body_hex": "026a282b800c018da983",
      "security_header_hex": "050001130d",
      "associated_data_hex": "2001012cf011050001130d",
      "nonce_hex": "02012c0001130d",
      "ccm_first_block_b0_hex": "5f02012c0001130d0000000000000013",
      "plaintext_hex": "026a282b800c018da983000000000000000000",
      "ciphertext_hex": "100c623dbfa6e765cd56d420ddd1376015e9f8",
      "tag_hex": "ac76b679a87d08c5",
      "information_field_hex": "050001130d100c623dbfa6e765cd56d420ddd1376015e9f8ac76b679a87d08c5",
      "frame_hex": "2301012cf011050001130d100c623dbfa6e765cd56d420ddd1376015e9f8ac76b679a87d08c5",
      "receiver": {
        "state": "Unit 0xF011, key 5 loaded for net 1, message not heard before",
        "clock_unix": 1781017473,
        "clock_utc": "2026-06-09T15:04:33Z"
      },
      "expect": "accept",
      "rejected_at_step": null
    },
    {
      "id": "TV-03",
      "what": "Assignment from console",
      "link_header_hex": "2301f011012c",
      "frame_size": "M",
      "key": "net1_net_key",
      "key_number": 5,
      "sender_message_count": 1048577,
      "derived_keys": null,
      "body_hex": "056a282bd9018da986021b420700bf3e87f82a34343130204845535045522052442c204741544520322c20475241592053544f434b20545241494c4552",
      "security_header_hex": "0500100001",
      "associated_data_hex": "2001f011012c0500100001",
      "nonce_hex": "02f01100100001",
      "ccm_first_block_b0_hex": "5f02f011001000010000000000000063",
      "plaintext_hex": "056a282bd9018da986021b420700bf3e87f82a34343130204845535045522052442c204741544520322c20475241592053544f434b20545241494c45520000000000000000000000000000000000000000000000000000000000000000000000000000",
      "ciphertext_hex": "0c738e7c53153ca755160328c237754d687a0231d5c677c4a2e747459590501c89d2f847c8abe44a68dcac681208ff2688f9a0000c8ebde9feb85cd9cecc00ac6ca47cc10687ea01454f8f2ab250112da190b6a9916ad1cc30141d4bc9bd876fce782b",
      "tag_hex": "91babcea19283efb",
      "information_field_hex": "05001000010c738e7c53153ca755160328c237754d687a0231d5c677c4a2e747459590501c89d2f847c8abe44a68dcac681208ff2688f9a0000c8ebde9feb85cd9cecc00ac6ca47cc10687ea01454f8f2ab250112da190b6a9916ad1cc30141d4bc9bd876fce782b91babcea19283efb",
      "frame_hex": "2301f011012c05001000010c738e7c53153ca755160328c237754d687a0231d5c677c4a2e747459590501c89d2f847c8abe44a68dcac681208ff2688f9a0000c8ebde9feb85cd9cecc00ac6ca47cc10687ea01454f8f2ab250112da190b6a9916ad1cc30141d4bc9bd876fce782b91babcea19283efb",
      "receiver": {
        "state": "Unit 0x012C, key 5 loaded for net 1, message not heard before",
        "clock_unix": 1781017562,
        "clock_utc": "2026-06-09T15:06:02Z"
      },
      "expect": "accept",
      "rejected_at_step": null
    },
    {
      "id": "TV-04",
      "what": "Query return from console",
      "link_header_hex": "2301f011012c",
      "frame_size": "L",
      "key": "net1_net_key",
      "key_number": 5,
      "sender_message_count": 1048578,
      "derived_keys": null,
      "body_hex": "076a282c44018da9868d5245472056414c494420544852552031322f32362e203230313420464541544845524c4954452053544f434b2054524c52204752592e2056494e204c4153542036203131393034322e20524f204c415552454c204d542e204e4f2057414e5453204e4f2053544f50532e20434845434b204252414e4420494e535020504150455253204946204c4f414445442e",
      "security_header_hex": "0500100002",
      "associated_data_hex": "2001f011012c0500100002",
      "nonce_hex": "02f01100100002",
      "ccm_first_block_b0_hex": "5f02f0110010000200000000000000c3",
      "plaintext_hex": "076a282c44018da9868d5245472056414c494420544852552031322f32362e203230313420464541544845524c4954452053544f434b2054524c52204752592e2056494e204c4153542036203131393034322e20524f204c415552454c204d542e204e4f2057414e5453204e4f2053544f50532e20434845434b204252414e4420494e535020504150455253204946204c4f414445442e0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
      "ciphertext_hex": "36fe4e6cbd578813906aaa81c2499b8a7db88d9f2d2b147412a035db00949b25cc690163d3be477cebf8e547ddb5682632d8b51d36dc9e2d8aee50078184e7a79dc1e3626ff86e1535a747e4a6aa346a9b1cad422dc11b04bb1716184d25adbdf7d6c7bf86809bdc99fc0de322709e2219b57b000ee4449410d4f79d91c2be845ad9d767f31ec9735f94a9120ba646c0c2baba7172de34362615e99cb20ab597f246c85c6fd9f80689fefe62192bb59c32f40e7e04a648bbf02f28aeb998e408a93d65",
      "tag_hex": "e0b630104b140098",
      "information_field_hex": "050010000236fe4e6cbd578813906aaa81c2499b8a7db88d9f2d2b147412a035db00949b25cc690163d3be477cebf8e547ddb5682632d8b51d36dc9e2d8aee50078184e7a79dc1e3626ff86e1535a747e4a6aa346a9b1cad422dc11b04bb1716184d25adbdf7d6c7bf86809bdc99fc0de322709e2219b57b000ee4449410d4f79d91c2be845ad9d767f31ec9735f94a9120ba646c0c2baba7172de34362615e99cb20ab597f246c85c6fd9f80689fefe62192bb59c32f40e7e04a648bbf02f28aeb998e408a93d65e0b630104b140098",
      "frame_hex": "2301f011012c050010000236fe4e6cbd578813906aaa81c2499b8a7db88d9f2d2b147412a035db00949b25cc690163d3be477cebf8e547ddb5682632d8b51d36dc9e2d8aee50078184e7a79dc1e3626ff86e1535a747e4a6aa346a9b1cad422dc11b04bb1716184d25adbdf7d6c7bf86809bdc99fc0de322709e2219b57b000ee4449410d4f79d91c2be845ad9d767f31ec9735f94a9120ba646c0c2baba7172de34362615e99cb20ab597f246c85c6fd9f80689fefe62192bb59c32f40e7e04a648bbf02f28aeb998e408a93d65e0b630104b140098",
      "receiver": {
        "state": "Unit 0x012C, key 5 loaded for net 1, message not heard before",
        "clock_unix": 1781017669,
        "clock_utc": "2026-06-09T15:07:49Z"
      },
      "expect": "accept",
      "rejected_at_step": null
    },
    {
      "id": "TV-05",
      "what": "Emergency on the regional net",
      "link_header_hex": "2307012cffff",
      "frame_size": "S",
      "key": "regional_net_key",
      "key_number": 9,
      "sender_message_count": 70420,
      "derived_keys": null,
      "body_hex": "036a282ca01b41eba8bf3eb6d80102",
      "security_header_hex": "0900011314",
      "associated_data_hex": "2007012cffff0900011314",
      "nonce_hex": "02012c00011314",
      "ccm_first_block_b0_hex": "5f02012c000113140000000000000013",
      "plaintext_hex": "036a282ca01b41eba8bf3eb6d8010200000000",
      "ciphertext_hex": "2403883abf222254bd5fd0df13f3fe20a4c7d7",
      "tag_hex": "09574a430aec1173",
      "information_field_hex": "09000113142403883abf222254bd5fd0df13f3fe20a4c7d709574a430aec1173",
      "frame_hex": "2307012cffff09000113142403883abf222254bd5fd0df13f3fe20a4c7d709574a430aec1173",
      "receiver": {
        "state": "Unit 0x0130, key 9 loaded for net 7, message not heard before",
        "clock_unix": 1781017761,
        "clock_utc": "2026-06-09T15:09:21Z"
      },
      "expect": "accept",
      "rejected_at_step": null
    },
    {
      "id": "TV-06",
      "what": "New net key sent by the console to one terminal. Body as laid out in the specification",
      "link_header_hex": "2301f011012c",
      "frame_size": "M",
      "key": "unit_message_key of terminal 0x012C",
      "key_number": 0,
      "sender_message_count": 1048579,
      "derived_keys": {
        "kdf": "SP 800-108 counter mode, HMAC-SHA-256, keyed with net1_master_key; see PG-2026-014 section 3.2",
        "unit_wrap_key": {
          "kdf_input_hex": "000000015342322d575241500001012c0100000100",
          "key_hex": "b3f426373179a53bdf1a52fb6d714c988f007fbeeb4384c005865dc58877c641"
        },
        "unit_message_key": {
          "kdf_input_hex": "000000015342322d4b4d53470001012c0100000100",
          "key_hex": "fd4253202041197280b26248f47d628e278ed25ba9faab973478bccdaa09057e"
        }
      },
      "wrapped_keys": [
        {
          "entry": "A",
          "net_id": 1,
          "key_number": 6,
          "takes_effect_unix": 1781020800,
          "key": "net1_new_net_key",
          "wrapping_key": "unit_wrap_key",
          "wrapped_key_hex": "f9d46fcfa4b5cb4ecdaad5e81a14e7101285b8b4a0b857bec10f2d1f1c5f94bf7d9e7503a1d6500d"
        }
      ],
      "body_hex": "206a282cc801066a283880f9d46fcfa4b5cb4ecdaad5e81a14e7101285b8b4a0b857bec10f2d1f1c5f94bf7d9e7503a1d6500d00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
      "security_header_hex": "0000100003",
      "associated_data_hex": "2001f011012c0000100003",
      "nonce_hex": "02f01100100003",
      "ccm_first_block_b0_hex": "5f02f011001000030000000000000063",
      "plaintext_hex": "206a282cc801066a283880f9d46fcfa4b5cb4ecdaad5e81a14e7101285b8b4a0b857bec10f2d1f1c5f94bf7d9e7503a1d6500d000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
      "ciphertext_hex": "b85b96d9f5b60835321180af8df038132842927ecf52fe14b95addf9df8300f3a895db944b48539c4a586f44fb74a9896bf6216b3ad9914772465bd325f46113ca79f3212b9e049f349b58669f7f92131fd11ac3f5f1e90a82c080dbf1ba9657bacc5f",
      "tag_hex": "fe8811cacc7d5398",

… (the rest is in the original file)
```
