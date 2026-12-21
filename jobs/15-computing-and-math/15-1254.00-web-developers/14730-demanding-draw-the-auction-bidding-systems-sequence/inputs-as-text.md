# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## NX-CG-2\_Certification-Guide\_Parts-3-4.pdf

[Open the file](inputs/NX-CG-2_Certification-Guide_Parts-3-4.pdf) · PDF, 10 KB

```
--- page 1 of 4 ---
NX-CG-2 issue 7, extract. Application C-0412
1
NORTHWAY AUCTION EXCHANGE
Connected Saleroom Certification
Guide
Extract for applicants: Part 3, Connection rules. Part 4, Interaction diagrams. Annex
1, Timers.
Document
NX-CG-2, issue 7
In force
1 March 2026
Applies to
Connect version 2.3 and later
Owner
A. Clark, Director of Saleroom Connections
Issued to
Baggs Square Auction Gallery, Utica, NY. Application C-0412
Parts 1 and 2 (eligibility, fees, deposits) and Part 5 (load testing) have been supplied separately and are not
needed for the diagrams.

--- page 2 of 4 ---
NX-CG-2 issue 7, extract. Application C-0412
2
Part 3. Connection rules
A connected saleroom is one in which bids from Exchange bidders compete with bids in the room and bids
from the saleroom’s own website. The rules below are what the Exchange relies on when it tells a bidder
where he or she stands. They bind from the opening of the first lot to ten minutes after the last.
In this Part, “the saleroom” means the applicant’s systems and staff together. “Received” means arrival at
the saleroom’s public address.
Rule
Requirement
CR-1
Answer in time
Every bid is answered within 2,500 ms of the Exchange’s first transmission, either
with a final disposition or with 202 (pending). Where the answer is 202, the final
disposition follows as a bid.disposition event within 5,000 ms of the first transmission.
CR-2
One reference, one
disposition
A bid_ref has one final disposition, however many times the request is received or
processed. Every answer and every event concerning that bid_ref agrees with it.
CR-3
Accepted means
recorded
“Accepted” is given only after the bid has been committed to the saleroom’s
permanent record.
CR-4
Displacement
When an accepted Exchange bid ceases to lead, the Exchange is told within 1,000 ms
by an event that names it in outbid_ref, or by lot.correction.
CR-5
One leader
At any moment a lot has one leading bid. Bids of equal amount are ranked by the
saleroom’s published terms, and the system applies those terms.
CR-6
Sequence
Events carry seq, starting at 1 for the sale and rising by one. No number is skipped, and
none is used for two different events, whatever is restarted during the sale. Order of
seq is the order in which the changes took effect.
CR-7
Delivery
Each event is sent until the Exchange answers 200. No event is abandoned, and no
change in a lot’s state goes unreported.
CR-8
Snapshot
The snapshot carries as_of_seq. It contains the effect of every event up to and
including that seq, and of none after it.
CR-9
Closing
Every bid received before the hammer is decided on its merits. The saleroom sends
lot.closing before lot.sold or lot.passed, at fair warning or at the hammer as it chooses,
and sends lot.sold or lot.passed only when every bid listed in in_flight has a final
disposition.
CR-10
Result
lot.sold or lot.passed is sent within 5,000 ms of the hammer.
CR-11
Corrections
A change that removes or lowers a leading bid is reported by lot.correction, with the
reason and the full state of the lot after the change.
CR-12
Time
occurred_at is within 500 ms of UTC.

--- page 3 of 4 ---
NX-CG-2 issue 7, extract. Application C-0412
3
Part 4. Interaction diagrams
4.1 Purpose
The certification panel reads the diagrams in place of the applicant’s code. From each sheet a reader who has
not seen the code must be able to tell which processes take part, what passes between them, in what order,
what is guaranteed and what only happens to be so, how long each party will wait, and what each party
believes at the end.
4.2 Scenarios
Scenario
A
A bid from an Exchange bidder is received, decided and published, to the Exchange, to the room and to the
saleroom’s own website. Include any call made to the Exchange while the bid is being decided.
B
A bid from an Exchange bidder is not answered before a timer runs out. Cover every timer on the path, at
either side.
C
A bid in the room and an Exchange bid, for the same amount on the same lot, are entered at the same moment.
D
Fair warning, hammer and result, with an Exchange bid on its way when the hammer falls.
E
The event feed is interrupted and resumed. Cover an Exchange that does not answer, and a restart of the
process that sends the feed.
F
Before the hammer, (i) a bidder withdraws the leading bid, and (ii) the clerk has entered a bid that was never
made.
4.3 As deployed and as proposed
Each scenario is drawn as the system is deployed on the date of submission (sheets A-D1, B-D1 and so on).
Where the deployed interaction departs from a rule in Part 3, the place is marked on the deployed sheet with
the number of the rule, and a second sheet (A-P1, B-P1 and so on) shows the interaction the applicant will
operate on the opening day. The proposed sheets are read as one design: a change shown on one sheet is
carried through to all the others.
4.4 Drawing
UML 2.5 sequence notation. One lifeline for each separately running process, and for each person who acts;
replicas of a process are drawn separately where it matters which of them acts. Messages are numbered.
Waiting calls, messages sent without waiting, and replies are drawn with their proper arrows. Alternatives,
options, loops and concurrent paths are drawn as combined fragments with their guards. Time limits are
shown with their values where they run. The point at which a bid becomes permanent is marked.
At the foot of each sheet, for each distinct outcome, state what the saleroom’s record holds and what the
Exchange holds for the lot: amount, leader, and the disposition of each bid_ref.
Sheets are ANSI B (11 × 17 in) landscape, with a title block giving applicant, application number, sheet
number, deployed or proposed, release and date. No lettering below 7 point at full size. A scenario may run
to more than one sheet.

--- page 4 of 4 ---
NX-CG-2 issue 7, extract. Application C-0412
4
4.5 Conformance schedule
A table, bound in with the sheets. For each of CR-1 to CR-12: whether the deployed system meets it, does
not, or meets it only under stated conditions; the sheet and the evidence (file and place, or time in the log);
and the position on the opening day.
4.6 Covering letter
Not more than two pages. The letter gives the applicant’s position on each rule not met, any point on which a
rule and the saleroom’s own practice or published terms pull against one another, and the course the
applicant has taken and why.
Annex 1. Timers kept by the Exchange
Timer
Value
On expiry
Bid answer
2,500 ms from each transmission
Connection closed; same bid_ref sent again.
Three transmissions in all.
Pending bid
5,000 ms from first transmission
Bid listed for manual enquiry; bidder shown
“not placed”.
Limit enquiry (our
answer)
2,500 ms
503 returned to the saleroom.
Closing answer
1,000 ms at most; median 120 ms
None. The Exchange always answers within this
time when the line is up.
Result
5,000 ms from the hammer
Lot shown to bidders as “awaiting result”.
Reopening
60 s from lot.sold
lot.reopened refused.
Network time between the Exchange and salerooms in New York State is ordinarily 30 to 60 ms in each
direction.
```

## Saleroom-procedures-2026-06.docx

[Open the file](inputs/Saleroom-procedures-2026-06.docx) · Word document, 38 KB

Baggs Square Auction Gallery, Utica. Folake Watson, saleroom manager. Revised 2 June 2026 with Marcus Hunt, ahead of the June rehearsal.

#### 1. Who does what

| Post                         | Who                                | At                                                                          |
|------------------------------|------------------------------------|-----------------------------------------------------------------------------|
| Auctioneer                   | Marcus Hunt (Ethan Nunez relieves) | Podium. Has the hammer button.                                              |
| Clerk                        | Folake Watson                      | Podium computer. Enters every bid taken in the room, fair warning and UNDO. |
| Telephones and absentee book | Charles Wilson, two others         | Side table. Bids called to the auctioneer as if in the room.                |
| Internet desk                | Tuan Wood                          | Back office, on the server side.                                            |
| Owner                        | Beverly Papadakis                  | Floor. Any dispute over a lot goes to her after the sale.                   |

#### 2. Pace

Mr. Hunt sells about 75 lots an hour, so 48 seconds a lot from opening to hammer, and the July sale is 410 lots. He does not wait for a machine. At the hammer the SOLD board lights within one second. The room pays attention to the board and the next lot is being carried in by then. Once the board shows a lot sold it is not changed, unless the auctioneer himself reopens the lot.

#### 3. Taking bids

- The clerk enters each room bid as the auctioneer takes it. The screen shows the asking figure, and the clerk presses ENTER with the paddle number.

- Bids from our website and from the Exchange come up on the screen in blue. Mr. Hunt calls them as “on the internet” and asks for the next figure.

- If the room and the internet arrive on one figure together, we follow paragraph 8 of the Terms. The clerk does not have to do anything.

#### 4. Fair warning and hammer

Mr. Hunt gives fair warning on every lot and the clerk presses FAIR WARNING. It is usually three seconds from there to the hammer, sometimes two, and up to six when he thinks someone is wavering. A good third of our last bids come in after fair warning. He watches the room and the blue line together. He presses the hammer button himself as the hammer comes down.

If there is no bid on a lot it is passed with the same button.

#### 5. UNDO

UNDO takes off the last bid and puts the lot back to the one before. We use it in two cases.

- The clerk has keyed something that was not bid: wrong figure, wrong paddle, a nod that was not a bid.

- The bidder calls out that they withdraw before the hammer. Mr. Hunt allows it. It happens perhaps twice a sale.

UNDO can be pressed only while the lot is open.

#### 6. The podium computer

It lives in the lockbox under the podium and is on the house network by cable. It is not joined to the office domain. It has no internet of its own, so after a flat battery or the clocks changing the time has to be put right by hand from the wall clock. Switch it on one hour before the sale and check that the board lights.

#### 7. If the internet goes down

Carry on selling. Mr. Hunt announces that internet bidding is suspended and asks the Exchange to tell its bidders. The room must be able to bid, and lots must be able to be sold, with no internet line at all.

#### Appendix. From the printed Terms of Sale, 2026

5\. The auctioneer regulates the bidding. He may refuse any bid, and may divide, withdraw or combine lots.

6\. Bidding steps are: to \$100, \$10; to \$500, \$25; to \$1,000, \$50; to \$2,000, \$100; to \$5,000, \$250; to \$10,000, \$500; above that, \$1,000.

7\. Bids may be made in the room, by telephone, by absentee form, on our website, or through an online exchange named in the sale notice. Internet bidders may bid on every lot until the hammer falls, on the same footing as the room.

8\. If a bid in the room and an internet bid are for the same amount, the bid in the room is preferred, provided the auctioneer has not already called for the next figure. Between two internet bids of the same amount, the first received is preferred.

9\. An internet bid is made when it is received by the Gallery’s system. The Gallery is not answerable for bids that are delayed or lost before they reach it.

10\. Each lot is sold to the highest bidder at the hammer. The buyer’s premium is 20% in the room and 25% on the internet.

11\. The Gallery’s record of the sale is prima facie evidence of the bids made.

## compose.production.yml

[Open the file](inputs/compose.production.yml) · YAML, 2 KB

```
# Rostrum production stack. Release 4.6.1, deployed 9 June 2026 (C. Wilson)
#
# Host ROST-WEB, Dell in the back office, 192.168.40.10. Everything below except
# "console" runs there. "console" runs on the podium computer, PODIUM,
# 192.168.40.21, from the same file:
#     docker compose --profile podium up -d console

x-common: &common
  restart: unless-stopped
  logging:
    driver: json-file
    options: { max-size: "20m", max-file: "5" }

x-env: &env
  SALE_ID: "2607"
  DATABASE_URL: postgres://rostrum:${PG_PASSWORD}@192.168.40.10:5432/rostrum
  REDIS_URL: redis://192.168.40.10:6379/0

services:
  edge:
    <<: *common
    image: nginx:1.27
    ports: ["443:443"]
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf:ro
      - ./certs:/etc/nginx/certs:ro
    depends_on: [gateway-1, gateway-2]

  gateway-1: &gateway
    <<: *common
    image: registry.baggssquareauctions.com/rostrum:4.6.1
    command: node gateway.js
    environment:
      <<: *env
      SERVICE_NAME: gateway-1
      REPLY_WAIT_MS: "3000"
      REPLY_KEEP_S: "600"
      CONNECT_SECRET: ${CONNECT_SECRET}

  gateway-2:
    <<: *gateway
    environment:
      <<: *env
      SERVICE_NAME: gateway-2
      REPLY_WAIT_MS: "3000"
      REPLY_KEEP_S: "600"
      CONNECT_SECRET: ${CONNECT_SECRET}

  engine:
    <<: *common
    image: registry.baggssquareauctions.com/rostrum:4.6.1
    command: node engine.js
    environment:
      <<: *env
      CONNECT_URL: https://connect.northway-exchange.example
      CONNECT_TOKEN: ${CONNECT_TOKEN}
      LIMIT_THRESHOLD: "1000"
      LIMIT_TIMEOUT_MS: "2500"
      LIMIT_CACHE_TTL_S: "900"

  relay:
    <<: *common
    image: registry.baggssquareauctions.com/rostrum:4.6.1
    command: node relay.js
    mem_limit: 128m
    environment:
      <<: *env
      CONNECT_URL: https://connect.northway-exchange.example
      CONNECT_TOKEN: ${CONNECT_TOKEN}
      RELAY_TIMEOUT_MS: "1500"

  console:
    <<: *common
    profiles: [podium]
    image: registry.baggssquareauctions.com/rostrum:4.6.1
    command: node console.js
    ports: ["7000:7000"]
    environment:
      <<: *env

  redis:
    <<: *common
    image: redis:7.2
    command: redis-server --appendonly yes --appendfsync everysec
    ports: ["192.168.40.10:6379:6379"]
    volumes: [redis-data:/data]

  postgres:
    <<: *common
    image: postgres:16
    ports: ["192.168.40.10:5432:5432"]
    environment:
      POSTGRES_USER: rostrum
      POSTGRES_PASSWORD: ${PG_PASSWORD}
    volumes: [pg-data:/var/lib/postgresql/data]

volumes:
  redis-data:
  pg-data:
```

## connect-v2-reference.yaml

[Open the file](inputs/connect-v2-reference.yaml) · YAML, 10 KB

```
openapi: 3.0.3
info:
  title: Northway Connect
  version: 2.3.0
  description: |
    Reference for connected salerooms. Read with the Certification Guide, which
    sets the connection rules (CR-1 to CR-12).

    Two directions are described here. Paths under /connect/v2 are served by the
    saleroom and called by the Exchange. Paths under /v2 are served by the
    Exchange and called by the saleroom.

    All times are UTC, RFC 3339, to the millisecond. Amounts are US dollars.
  contact:
    name: Nicole Fuller, Integration Engineering
servers:
  - url: https://connect.northway-exchange.example
    description: Exchange (production)

paths:

  # ---------------------------------------------------------------------------
  # Served by the saleroom
  # ---------------------------------------------------------------------------

  /connect/v2/bidders:
    post:
      summary: Bidder approved for the sale
      description: |
        Sent once for each bidder when the Exchange approves them, normally days
        before the sale and at the latest five minutes before the bidder's first bid.
      requestBody:
        content:
          application/json:
            schema:
              type: object
              required: [sale_id, bidder, display_name]
              properties:
                sale_id: { type: string, example: "2607" }
                bidder: { type: string, example: "88-4471" }
                display_name: { type: string, example: "R. D., Cazenovia NY" }
      responses:
        "201": { description: Registered }

  /connect/v2/bids:
    post:
      summary: Place a bid on behalf of an Exchange bidder
      description: |
        The Exchange starts a 2,500 ms timer when it sends. If no complete answer
        has arrived when the timer runs out, the Exchange closes the connection and
        sends the same request again with the same bid_ref. It sends three times in
        all. After the third the bid is shown to the bidder as "not placed" and the
        reference is listed for manual enquiry.

        A 5xx answer counts as no answer; the next transmission is sent when the
        timer runs out.

        "accepted" and "rejected" are final. On "rejected" the bidder is told at once
        that the bid was refused and is invited to bid the current asking price.
      parameters:
        - { name: X-Connect-Signature, in: header, required: true, schema: { type: string }, description: HMAC-SHA256 of the body }
        - { name: X-Bid-Ref, in: header, required: true, schema: { type: string }, description: Same value as bid_ref }
      requestBody:
        content:
          application/json:
            schema:
              type: object
              required: [bid_ref, sale_id, lot_no, bidder, amount]
              properties:
                bid_ref: { type: string, example: NX-7F20B6 }
                sale_id: { type: string }
                lot_no: { type: integer }
                bidder: { type: string }
                amount: { type: number }
      responses:
        "200":
          description: Final disposition
          content:
            application/json:
              schema:
                type: object
                required: [bid_ref, disposition]
                properties:
                  bid_ref: { type: string }
                  disposition: { type: string, enum: [accepted, rejected] }
                  reason:
                    type: string
                    enum: [below_minimum, lot_closed, over_limit, limit_unavailable, unknown_bidder]
        "202":
          description: |
            Received and not yet decided. The Exchange stops its timer, shows the
            bidder "waiting for the saleroom", and expects a bid.disposition event.
          content:
            application/json:
              schema:
                type: object
                properties:
                  bid_ref: { type: string }
                  disposition: { type: string, enum: [pending] }

  /connect/v2/sales/{sale_id}/snapshot:
    get:
      summary: Whole position of the sale
      description: |
        Requested by the Exchange when it finds a gap in seq, and by an Exchange
        operator at any time. While it waits the Exchange holds back any event it
        has received beyond the gap. It then sets every lot from the snapshot,
        discards held events with seq at or below as_of_seq, applies the rest, and
        goes on from there.

        If as_of_seq is absent the snapshot cannot be placed in the feed. The sale
        is marked "unsynchronized" and Exchange bidding on it is suspended until an
        operator intervenes.
      responses:
        "200":
          description: Snapshot
          content:
            application/json:
              schema:
                type: object
                required: [sale_id, as_of_seq, lots]
                properties:
                  sale_id: { type: string }
                  as_of_seq: { type: integer, description: seq of the last event whose effect is in this snapshot }
                  lots: { type: array, items: { $ref: "#/components/schemas/LotState" } }

  # ---------------------------------------------------------------------------
  # Served by the Exchange
  # ---------------------------------------------------------------------------

  /v2/bidders/{bidder}/limit:
    get:
      summary: Bidder's credit limit
      description: |
        The limit is computed when asked for, from the bidder's deposits and open
        purchases. Median answer 310 ms; 99th percentile 2,300 ms; the Exchange
        gives up and answers 503 at 2,500 ms.

        The enquiry may be made at any time after the bidder has been approved. A
        saleroom may rely on a limit for 15 minutes from as_of. Ten enquiries a
        second per saleroom.
      responses:
        "200":
          description: Limit
          content:
            application/json:
              schema:
                type: object
                properties:
                  bidder: { type: string }
                  limit: { type: number, example: 5000 }
                  as_of: { type: string, format: date-time }
        "503": { description: Not available }

  /v2/sales/{sale_id}/events:
    post:
      summary: Report what has happened in the saleroom
      description: |
        Events are applied in order of seq.

        * seq at or below the highest already held: answered 200 with
          {"ignored": seq}. Nothing is applied.
        * seq one above the highest held: applied, answered 200 with {"received": seq}.
        * seq further ahead: held, answered 200 with {"received": seq}, and a
          snapshot is requested.

        Event types

        lot.opened      Bidding opens at amount.
        lot.price       New leading bid. Applied when amount is higher than the amount
                        held for the lot, or is equal to it and outbid_ref names the
                        bid that has been displaced. Otherwise it is treated as a stray and not
                        applied. Also reopens intake after lot.closing.
        lot.closing     The Exchange closes intake on the lot and answers 200 with
                        {"received": seq, "intake": "closed", "in_flight": [bid_ref, ...]}.
                        in_flight lists bids sent to the saleroom for which the
                        Exchange has no final disposition. Median answer 120 ms,
                        never more than 1,000 ms. Bids in flight keep their timers and
                        may still be sent again.
        bid.disposition Final disposition of one bid_ref.
        lot.correction  Sets the lot outright to the state given, whatever was held.
                        reason is entry_error or retracted. leader may be "none".
        lot.sold        Lot sold at amount to leader. If the Exchange holds an accepted
                        bid at that amount or higher which has not been displaced, and
                        it is not leader_ref, the lot is recorded as "disputed".
        lot.passed      Lot closed without a sale.
        lot.reopened    Bidding resumes on a lot that had been sold or passed, in the
                        state given. Accepted up to 60 seconds after lot.sold.
      requestBody:
        content:
          application/json:
            schema:
              type: object
              required: [seq, type, occurred_at]
              properties:
                seq: { type: integer }
                type:
                  type: string
                  enum: [lot.opened, lot.price, lot.closing, bid.disposition, lot.correction, lot.sold, lot.passed, lot.reopened]
                lot_no: { type: integer }
                amount: { type: number }
                asking: { type: number }
                leader: { type: string, enum: [exchange, saleroom, none] }
                leader_ref: { type: string, description: bid_ref, when the leader is an Exchange bid }
                outbid_ref: { type: string, description: bid_ref of the Exchange bid displaced by this event }
                bid_ref: { type: string }
                disposition: { type: string, enum: [accepted, rejected] }
                reason: { type: string }
                occurred_at: { type: string, format: date-time }
      responses:
        "200": { description: Received or ignored }
        "503": { description: Try again }

components:
  schemas:
    LotState:
      type: object
      required: [lot_no, status, amount, asking, leader]
      properties:
        lot_no: { type: integer }
        status: { type: string, enum: [waiting, open, closing, sold, passed] }
        amount: { type: number }
        asking: { type: number }
        leader: { type: string, enum: [exchange, saleroom, none] }
        leader_ref: { type: string, nullable: true }
```

## console.js

[Open the file](inputs/console.js) · JavaScript code, 6 KB

```
'use strict';
/*
 * Rostrum 4.6.1 - saleroom console
 * Runs on the podium computer. The clerk's screen and the auctioneer's hammer
 * button both post here; the SOLD board listens on /board.
 * Talks straight to Postgres and Redis on the office server over the house LAN
 * so that the room never waits on the internet side.
 *
 * Maintainer: T. Wood                                   last change 2026-05-19
 */
const http = require('http');
const express = require('express');
const { WebSocketServer } = require('ws');
const Redis = require('ioredis');
const { Pool } = require('pg');

const SALE = process.env.SALE_ID;
const db = new Pool({ connectionString: process.env.DATABASE_URL, max: 4 });
const redis = new Redis(process.env.REDIS_URL);
const feed = new Redis(process.env.REDIS_URL);

function log(msg, fields = {}) {
  const kv = Object.entries(fields).map(([k, v]) => `${k}=${v}`).join(' ');
  console.log(`${new Date().toISOString()} console ${msg} ${kv}`.trim());
}

const getLot = async (lotNo) => (await db.query(
  `SELECT *, next_bid(current_amount) AS asking FROM lots WHERE sale_id = $1 AND lot_no = $2`,
  [SALE, lotNo]
)).rows[0];

async function publish(ev) {
  const msg = { ...ev, occurredAt: new Date().toISOString() };
  log('publish', { type: ev.type, lot: ev.lotNo, amt: ev.amount ?? '-' });
  await redis.publish('lotfeed', JSON.stringify(msg));
}

const app = express();
app.use(express.json());
app.use(express.static('public')); // clerk screen

app.post('/open', async (req, res) => {
  const { lotNo, start } = req.body;
  await db.query(
    `UPDATE lots SET status = 'open', current_amount = $3, opened_at = now() WHERE sale_id = $1 AND lot_no = $2`,
    [SALE, lotNo, start]
  );
  log('open', { lot: lotNo, start });
  const lot = await getLot(lotNo);
  await publish({ type: 'lot.opened', lotNo, amount: Number(start), asking: Number(lot.asking) });
  res.json({ ok: true });
});

app.post('/floor-bid', async (req, res) => {
  const { lotNo, amount, paddle } = req.body;
  const lot = await getLot(lotNo);
  log('floor-bid', { lot: lotNo, paddle, amt: amount, current: lot.current_amount, asking: lot.asking });
  if (lot.status !== 'open') return res.status(409).json({ error: 'lot_closed' });
  if (amount < Number(lot.asking)) return res.status(409).json({ error: 'below_minimum', asking: lot.asking });

  await db.query(
    `INSERT INTO bids (lot_id, source, bidder, amount) VALUES ($1, 'floor', $2, $3)`,
    [lot.id, paddle, amount]
  );
  const { rows: [after] } = await db.query(
    `UPDATE lots
        SET current_amount = $2, leader_source = 'floor', leader_ref = NULL, leader_bidder = $3, updated_at = now()
      WHERE id = $1
  RETURNING next_bid(current_amount) AS asking`,
    [lot.id, amount, paddle]
  );
  log('floor-bid written', { lot: lotNo, paddle, amt: amount });
  await publish({
    type: 'lot.price', lotNo, amount, asking: Number(after.asking), leaderSource: 'floor',
  });
  res.json({ ok: true });
});

app.post('/fair-warning', async (req, res) => {
  const { lotNo } = req.body;
  await publish({ type: 'lot.fair_warning', lotNo });
  res.json({ ok: true });
});

app.post('/hammer', async (req, res) => {
  const { lotNo } = req.body;
  log('hammer', { lot: lotNo });
  const { rows: [sold] } = await db.query(
    `UPDATE lots
        SET status = CASE WHEN leader_bidder IS NULL THEN 'passed' ELSE 'sold' END, hammer_at = $3
      WHERE sale_id = $1 AND lot_no = $2 AND status = 'open'
  RETURNING *`,
    [SALE, lotNo, new Date()]
  );
  if (!sold) return res.status(409).json({ error: 'not_open' });
  await publish({
    type: sold.status === 'sold' ? 'lot.sold' : 'lot.passed',
    lotNo,
    amount: Number(sold.current_amount),
    leaderSource: sold.leader_source,
    leaderRef: sold.leader_ref ?? undefined,
  });
  board({ lotNo, status: sold.status, amount: sold.current_amount, buyer: sold.leader_bidder });
  res.json({ ok: true });
});

// UNDO button: take off the last bid, put the lot back to the one before it.
app.post('/undo', async (req, res) => {
  const { lotNo } = req.body;
  const lot = await getLot(lotNo);
  if (lot.status !== 'open') return res.status(409).json({ error: 'not_open' });
  const { rows: [last] } = await db.query(
    `UPDATE bids SET voided = true
      WHERE id = (SELECT id FROM bids WHERE lot_id = $1 AND NOT voided ORDER BY id DESC LIMIT 1)
  RETURNING *`,
    [lot.id]
  );
  const { rows: [prev] } = await db.query(
    `SELECT * FROM bids WHERE lot_id = $1 AND NOT voided ORDER BY amount DESC, id LIMIT 1`,
    [lot.id]
  );
  log('undo', { lot: lotNo, off: last?.amount ?? '-', back_to: prev?.amount ?? '-' });
  if (!last || !prev) return res.status(409).json({ error: 'nothing_to_undo' });
  const { rows: [after] } = await db.query(
    `UPDATE lots
        SET current_amount = $2, leader_source = $3, leader_ref = $4, leader_bidder = $5, updated_at = now()
      WHERE id = $1
  RETURNING next_bid(current_amount) AS asking`,
    [lot.id, prev.amount, prev.source, prev.bid_ref, prev.bidder]
  );
  await publish({
    type: 'lot.price',
    lotNo,
    amount: Number(prev.amount),
    asking: Number(after.asking),
    leaderSource: prev.source,
    leaderRef: prev.source === 'exchange' ? prev.bid_ref : undefined,
  });
  res.json({ ok: true });
});

/* Clerk screen and SOLD board */
const server = http.createServer(app);
const screens = new WebSocketServer({ noServer: true });
const boards = new WebSocketServer({ noServer: true });
server.on('upgrade', (req, sock, head) => {
  const wss = req.url === '/board' ? boards : screens;
  wss.handleUpgrade(req, sock, head, (ws) => wss.emit('connection', ws, req));
});
function board(msg) {
  for (const ws of boards.clients) if (ws.readyState === ws.OPEN) ws.send(JSON.stringify(msg));
}

feed.subscribe('lotfeed');
feed.on('message', (_c, raw) => {
  const ev = JSON.parse(raw);
  log('feed recv', { type: ev.type, lot: ev.lotNo, amt: ev.amount ?? '-' });
  for (const ws of screens.clients) if (ws.readyState === ws.OPEN) ws.send(raw);
});

server.listen(7000, () => log('listening', { port: 7000 }));
```

## engine.js

[Open the file](inputs/engine.js) · JavaScript code, 5 KB

```
'use strict';
/*
 * Rostrum 4.6.1 - bid engine
 * Takes bids off the Redis stream "bidq" one at a time and decides them.
 * One container. Do not scale this service: order of decision is order of queue.
 *
 * Maintainer: T. Wood                                   last change 2026-06-08
 */
const Redis = require('ioredis');
const { Pool } = require('pg');

const CONNECT_URL = process.env.CONNECT_URL;
const CONNECT_TOKEN = process.env.CONNECT_TOKEN;
const LIMIT_THRESHOLD = Number(process.env.LIMIT_THRESHOLD || 1000);
const LIMIT_TIMEOUT_MS = Number(process.env.LIMIT_TIMEOUT_MS || 2500);
const LIMIT_CACHE_TTL_S = Number(process.env.LIMIT_CACHE_TTL_S || 900);

const db = new Pool({ connectionString: process.env.DATABASE_URL, max: 2 });
const redis = new Redis(process.env.REDIS_URL);
const queue = new Redis(process.env.REDIS_URL);

function log(msg, fields = {}) {
  const kv = Object.entries(fields).map(([k, v]) => `${k}=${v}`).join(' ');
  console.log(`${new Date().toISOString()} engine ${msg} ${kv}`.trim());
}

async function answer(id, body) {
  await redis.multi().lpush(`reply:${id}`, JSON.stringify(body)).expire(`reply:${id}`, 30).exec();
}

/* The Exchange holds its bidders' credit limits. Ask, and remember for 15 min. */
async function bidderLimit(bidder) {
  const cached = await redis.get(`limit:${bidder}`);
  if (cached !== null) return Number(cached);

  log('limit enquiry', { bidder });
  const t0 = Date.now();
  try {
    const res = await fetch(`${CONNECT_URL}/v2/bidders/${bidder}/limit`, {
      headers: { authorization: `Bearer ${CONNECT_TOKEN}` },
      signal: AbortSignal.timeout(LIMIT_TIMEOUT_MS),
    });
    if (!res.ok) throw new Error(`status ${res.status}`);
    const { limit } = await res.json();
    await redis.set(`limit:${bidder}`, limit, 'EX', LIMIT_CACHE_TTL_S);
    log('limit answer', { bidder, limit, ms: Date.now() - t0 });
    return Number(limit);
  } catch (err) {
    log('limit failed', { bidder, ms: Date.now() - t0, err: err.message });
    return null;
  }
}

async function decide(id, bid) {
  if (bid.source === 'exchange' && bid.amount >= LIMIT_THRESHOLD) {
    const limit = await bidderLimit(bid.bidder);
    if (limit === null) return answer(id, { disposition: 'rejected', reason: 'limit_unavailable' });
    if (bid.amount > limit) return answer(id, { disposition: 'rejected', reason: 'over_limit' });
  }

  const tx = await db.connect();
  let event = null;
  let body;
  try {
    await tx.query('BEGIN');
    const { rows: [lot] } = await tx.query(
      `SELECT id, lot_no, status, current_amount, next_bid(current_amount) AS asking,
              leader_source, leader_ref
         FROM lots WHERE sale_id = $1 AND lot_no = $2 FOR UPDATE`,
      [bid.sale, bid.lotNo]
    );
    log('read', { ref: bid.ref, lot: bid.lotNo, status: lot?.status, current: lot?.current_amount, asking: lot?.asking });

    if (!lot || lot.status !== 'open') {
      body = { disposition: 'rejected', reason: 'lot_closed' };
    } else if (bid.amount < Number(lot.asking)) {
      body = { disposition: 'rejected', reason: 'below_minimum', asking: Number(lot.asking) };
    } else {
      await tx.query(
        `INSERT INTO bids (lot_id, source, bid_ref, bidder, amount) VALUES ($1, $2, $3, $4, $5)`,
        [lot.id, bid.source, bid.ref, bid.bidder, bid.amount]
      );
      const { rows: [after] } = await tx.query(
        `UPDATE lots
            SET current_amount = $2, leader_source = $3, leader_ref = $4, leader_bidder = $5, updated_at = now()
          WHERE id = $1
      RETURNING next_bid(current_amount) AS asking`,
        [lot.id, bid.amount, bid.source, bid.ref, bid.bidder]
      );
      body = { disposition: 'accepted' };
      event = {
        type: 'lot.price',
        lotNo: bid.lotNo,
        amount: bid.amount,
        asking: Number(after.asking),
        leaderSource: bid.source,
        leaderRef: bid.ref,
        outbidRef: lot.leader_source === 'exchange' ? lot.leader_ref : undefined,
        occurredAt: new Date().toISOString(),
      };
    }
    await tx.query('COMMIT');
  } catch (err) {
    await tx.query('ROLLBACK');
    throw err;
  } finally {
    tx.release();
  }

  log(body.disposition === 'accepted' ? 'commit' : 'reject',
    { ref: bid.ref, lot: bid.lotNo, amt: bid.amount, reason: body.reason ?? '-' });

  if (event) await redis.publish('lotfeed', JSON.stringify(event));
  await answer(id, body);
}

async function take(entry) {
  const [entryId, f] = entry;
  const id = f[f.indexOf('id') + 1];
  const bid = JSON.parse(f[f.indexOf('bid') + 1]);
  log('take', { entry: entryId, ref: bid.ref });
  await decide(id, bid);
  await redis.xack('bidq', 'engine', entryId);
}

async function main() {
  await redis.xgroup('CREATE', 'bidq', 'engine', '$', 'MKSTREAM').catch(() => {});

  // Anything taken but not acknowledged before a restart comes first.
  const left = await queue.xreadgroup('GROUP', 'engine', 'e1', 'STREAMS', 'bidq', '0');
  for (const entry of left?.[0]?.[1] ?? []) await take(entry);

  log('ready');
  for (;;) {
    const got = await queue.xreadgroup(
      'GROUP', 'engine', 'e1', 'COUNT', 1, 'BLOCK', 5000, 'STREAMS', 'bidq', '>'
    );
    if (!got) continue;
    for (const entry of got[0][1]) await take(entry);
  }
}

main().catch((err) => { log('fatal', { err: err.message }); process.exit(1); });
```

## exchange-trace-C-0412-2026-06-11.csv

[Open the file](inputs/exchange-trace-C-0412-2026-06-11.csv) · CSV table, 8 KB

| ts\_utc | message | seq | type | lot\_no | bid\_ref | bidder | amount | leader | outbid\_ref | occurred\_at | http | elapsed\_ms | result |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-06-11T14:01:02.454Z | event in | 1 | lot.opened | 207 |   |   | 200 |   |   | 2026-06-11T14:01:03.812Z | 200 |   | applied |
| 2026-06-11T14:01:08.964Z | event in | 2 | lot.price | 207 |   |   | 225 | saleroom |   | 2026-06-11T14:01:08.916Z | 200 |   | applied |
| 2026-06-11T14:01:13.429Z | event in | 3 | lot.price | 207 |   |   | 250 | saleroom |   | 2026-06-11T14:01:14.784Z | 200 |   | applied |
| 2026-06-11T14:01:17.640Z | bid out |   |   | 207 | NX-7E41C2 | 90-1187 | 275 |   |   |   | 200 | 111 | accepted |
| 2026-06-11T14:01:17.748Z | event in | 4 | lot.price | 207 | NX-7E41C2 |   | 275 | exchange |   | 2026-06-11T14:01:17.700Z | 200 |   | applied |
| 2026-06-11T14:01:22.244Z | event in | 5 | lot.price | 207 |   |   | 300 | saleroom |   | 2026-06-11T14:01:23.602Z | 200 |   | applied |
| 2026-06-11T14:01:33.262Z | event in | 6 | lot.sold | 207 |   |   | 300 | saleroom |   | 2026-06-11T14:01:34.617Z | 200 |   | applied |
| 2026-06-11T14:01:45.203Z | event in | 7 | lot.opened | 208 |   |   | 500 |   |   | 2026-06-11T14:01:46.562Z | 200 |   | applied |
| 2026-06-11T14:01:50.781Z | event in | 8 | lot.price | 208 |   |   | 550 | saleroom |   | 2026-06-11T14:01:52.140Z | 200 |   | applied |
| 2026-06-11T14:01:55.318Z | bid out |   |   | 208 | NX-7E42A9 | 71-0093 | 600 |   |   |   | 200 | 104 | accepted |
| 2026-06-11T14:01:55.423Z | event in | 9 | lot.price | 208 | NX-7E42A9 |   | 600 | exchange |   | 2026-06-11T14:01:55.373Z | 200 |   | applied |
| 2026-06-11T14:02:01.510Z | event in | 10 | lot.price | 208 |   |   | 650 | saleroom | NX-7E42A9 | 2026-06-11T14:02:01.461Z | 200 |   | applied |
| 2026-06-11T14:02:05.858Z | event in | 11 | lot.price | 208 |   |   | 700 | saleroom |   | 2026-06-11T14:02:07.211Z | 200 |   | applied |
| 2026-06-11T14:02:11.154Z | event in | 12 | lot.price | 208 |   |   | 750 | saleroom |   | 2026-06-11T14:02:11.106Z | 200 |   | applied |
| 2026-06-11T14:02:19.588Z | event in | 13 | lot.sold | 208 |   |   | 750 | saleroom |   | 2026-06-11T14:02:20.946Z | 200 |   | applied |
| 2026-06-11T14:02:27.132Z | event in | 14 | lot.opened | 209 |   |   | 900 |   |   | 2026-06-11T14:02:28.487Z | 200 |   | applied |
| 2026-06-11T14:02:31.717Z | event in | 15 | lot.price | 209 |   |   | 950 | saleroom |   | 2026-06-11T14:02:33.071Z | 200 |   | applied |
| 2026-06-11T14:02:35.261Z | event in | 16 | lot.price | 209 |   |   | 1000 | saleroom |   | 2026-06-11T14:02:36.615Z | 200 |   | applied |
| 2026-06-11T14:02:38.059Z | event in | 17 | lot.price | 209 |   |   | 1100 | saleroom |   | 2026-06-11T14:02:39.418Z | 200 |   | applied |
| 2026-06-11T14:02:41.104Z | bid out |   |   | 209 | NX-7E4713 | 88-4471 | 1200 |   |   |   | 200 | 2308 | rejected: below\_minimum |
| 2026-06-11T14:02:41.193Z | limit enquiry in |   |   |   |   | 88-4471 |   |   |   |   | 200 | 2106 | limit 5000 |
| 2026-06-11T14:02:43.398Z | event in | 18 | lot.price | 209 | NX-7E4713 |   | 1200 | exchange |   | 2026-06-11T14:02:43.354Z | 200 |   | applied; leader\_ref on file as rejected |
| 2026-06-11T14:02:48.870Z | bid out |   |   | 209 | NX-7E474A | 88-4471 | 1300 |   |   |   | 200 | 107 | accepted |
| 2026-06-11T14:02:48.976Z | event in | 19 | lot.price | 209 | NX-7E474A |   | 1300 | exchange | NX-7E4713 | 2026-06-11T14:02:48.925Z | 200 |   | applied |
| 2026-06-11T14:03:02.056Z | event in | 20 | lot.sold | 209 | NX-7E474A |   | 1300 | exchange |   | 2026-06-11T14:03:03.411Z | 200 |   | applied |
| 2026-06-11T14:03:12.343Z | event in | 21 | lot.opened | 210 |   |   | 150 |   |   | 2026-06-11T14:03:13.702Z | 200 |   | applied |
| 2026-06-11T14:03:27.054Z | event in | 22 | lot.passed | 210 |   |   | 150 |   |   | 2026-06-11T14:03:28.413Z | 200 |   | applied |
| 2026-06-11T14:03:33.500Z | event in | 23 | lot.opened | 211 |   |   | 1800 |   |   | 2026-06-11T14:03:34.852Z | 200 |   | applied |
| 2026-06-11T14:03:38.266Z | event in | 24 | lot.price | 211 |   |   | 1900 | saleroom |   | 2026-06-11T14:03:39.623Z | 200 |   | applied |
| 2026-06-11T14:03:43.962Z | event in | 25 | lot.price | 211 |   |   | 2000 | saleroom |   | 2026-06-11T14:03:43.914Z | 200 |   | applied |
| 2026-06-11T14:03:50.175Z | event in | 26 | lot.price | 211 |   |   | 2250 | saleroom |   | 2026-06-11T14:03:51.532Z | 200 |   | applied |
| 2026-06-11T14:04:08.462Z | bid out |   |   | 211 | NX-7E4B90 | 90-1187 | 2500 |   |   |   | 200 | 1232 | rejected: lot\_closed |
| 2026-06-11T14:04:08.551Z | limit enquiry in |   |   |   |   | 90-1187 |   |   |   |   | 200 | 1057 | limit 7500 |
| 2026-06-11T14:04:09.253Z | event in | 27 | lot.sold | 211 |   |   | 2250 | saleroom |   | 2026-06-11T14:04:10.608Z | 200 |   | applied |
| 2026-06-11T14:04:20.123Z | event in | 28 | lot.opened | 212 |   |   | 600 |   |   | 2026-06-11T14:04:21.479Z | 200 |   | applied |
| 2026-06-11T14:04:24.641Z | event in | 29 | lot.price | 212 |   |   | 650 | saleroom |   | 2026-06-11T14:04:25.997Z | 200 |   | applied |
| 2026-06-11T14:04:29.311Z | bid out |   |   | 212 | NX-7E4D06 | 71-0093 | 700 |   |   |   | 200 | 106 | accepted |
| 2026-06-11T14:04:29.414Z | event in | 30 | lot.price | 212 | NX-7E4D06 |   | 700 | exchange |   | 2026-06-11T14:04:29.368Z | 200 |   | applied |
| 2026-06-11T14:04:34.797Z | event in | 31 | lot.price | 212 |   |   | 850 | saleroom |   | 2026-06-11T14:04:36.149Z | 200 |   | applied |
| 2026-06-11T14:04:38.167Z | event in | 32 | lot.price | 212 | NX-7E4D06 |   | 700 | exchange |   | 2026-06-11T14:04:39.524Z | 200 |   | not applied: amount not higher |
| 2026-06-11T14:04:41.708Z | event in | 33 | lot.price | 212 |   |   | 750 | saleroom |   | 2026-06-11T14:04:43.062Z | 200 |   | not applied: amount not higher |
| 2026-06-11T14:04:46.271Z | event in | 34 | lot.price | 212 |   |   | 800 | saleroom |   | 2026-06-11T14:04:46.222Z | 200 |   | not applied: amount not higher |
| 2026-06-11T14:04:50.371Z | event in | 35 | lot.price | 212 |   |   | 850 | saleroom |   | 2026-06-11T14:04:51.724Z | 200 |   | not applied: amount not higher |
| 2026-06-11T14:05:01.170Z | event in | 36 | lot.sold | 212 |   |   | 850 | saleroom |   | 2026-06-11T14:05:02.525Z | 200 |   | applied |
| 2026-06-11T14:05:08.286Z | event in | 37 | lot.opened | 213 |   |   | 375 |   |   | 2026-06-11T14:05:09.642Z | 200 |   | applied |
| 2026-06-11T14:05:12.519Z | event in | 38 | lot.price | 213 |   |   | 400 | saleroom |   | 2026-06-11T14:05:13.878Z | 200 |   | applied |
| 2026-06-11T14:05:17.206Z | bid out |   |   | 213 | NX-7E5011 | 71-0093 | 425 |   |   |   | 200 | 108 | accepted |
| 2026-06-11T14:05:17.313Z | event in | 39 | lot.price | 213 | NX-7E5011 |   | 425 | exchange |   | 2026-06-11T14:05:17.265Z | 200 |   | applied |
| 2026-06-11T14:05:22.038Z | event in | 40 | lot.price | 213 |   |   | 450 | saleroom |   | 2026-06-11T14:05:23.395Z | 200 |   | applied |
| 2026-06-11T14:05:27.613Z | bid out |   |   | 213 | NX-7E5038 | 71-0093 | 475 |   |   |   | 200 | 108 | accepted |
| 2026-06-11T14:05:27.718Z | event in | 41 | lot.price | 213 | NX-7E5038 |   | 475 | exchange |   | 2026-06-11T14:05:27.670Z | 200 |   | applied |
| 2026-06-11T14:05:41.424Z | event in | 42 | lot.sold | 213 | NX-7E5038 |   | 475 | exchange |   | 2026-06-11T14:05:42.782Z | 200 |   | applied |
| 2026-06-11T14:05:50.237Z | event in | 43 | lot.opened | 214 |   |   | 1000 |   |   | 2026-06-11T14:05:51.592Z | 200 |   | applied |
| 2026-06-11T14:05:55.468Z | event in | 44 | lot.price | 214 |   |   | 1100 | saleroom |   | 2026-06-11T14:05:56.825Z | 200 |   | applied |
| 2026-06-11T14:06:01.337Z | event in | 45 | lot.price | 214 |   |   | 1200 | saleroom |   | 2026-06-11T14:06:01.287Z | 200 |   | applied |
| 2026-06-11T14:06:12.907Z | event in | 46 | lot.price | 214 |   |   | 1300 | saleroom |   | 2026-06-11T14:06:12.864Z | 200 |   | applied |
| 2026-06-11T14:06:23.240Z | bid out |   |   | 214 | NX-7E52F8 | 88-4471 | 1400 |   |   |   | 200 | 105 | accepted |
| 2026-06-11T14:06:23.341Z | event in | 47 | lot.price | 214 | NX-7E52F8 |   | 1400 | exchange |   | 2026-06-11T14:06:23.298Z | 200 |   | applied |
| 2026-06-11T14:06:23.431Z | event in | 48 | lot.price | 214 |   |   | 1400 | saleroom |   | 2026-06-11T14:06:24.704Z | 200 |   | not applied: amount not higher |

… (18 more rows in the original file)

## gateway.js

[Open the file](inputs/gateway.js) · JavaScript code, 8 KB

```
'use strict';
/*
 * Rostrum 4.6.1 - gateway
 * Public HTTP API for house bidders, inbound half of Northway Connect v2,
 * and the live feed sockets. Two containers run this file (gateway-1, gateway-2).
 *
 * Maintainer: T. Wood                                   last change 2026-06-04
 */
const http = require('http');
const crypto = require('crypto');
const express = require('express');
const { WebSocketServer } = require('ws');
const Redis = require('ioredis');
const { createPool } = require('generic-pool');
const { Pool } = require('pg');

const NAME = process.env.SERVICE_NAME || 'gateway';
const SALE = process.env.SALE_ID;
const REPLY_WAIT_MS = Number(process.env.REPLY_WAIT_MS || 3000);
const REPLY_KEEP_S = Number(process.env.REPLY_KEEP_S || 600);
const CONNECT_SECRET = process.env.CONNECT_SECRET;

const db = new Pool({ connectionString: process.env.DATABASE_URL, max: 10 });
const redis = new Redis(process.env.REDIS_URL);
const feed = new Redis(process.env.REDIS_URL);

// BLPOP ties up a connection for as long as it waits, so each waiter borrows one.
const waiters = createPool(
  {
    create: async () => new Redis(process.env.REDIS_URL),
    destroy: async (c) => c.disconnect(),
  },
  { min: 4, max: 60 }
);

function log(msg, fields = {}) {
  const kv = Object.entries(fields).map(([k, v]) => `${k}=${v}`).join(' ');
  console.log(`${new Date().toISOString()} ${NAME} ${msg} ${kv}`.trim());
}

const app = express();
app.use(
  express.json({
    limit: '32kb',
    verify: (req, _res, buf) => { req.rawBody = buf; },
  })
);

/* ------------------------------------------------------------------ */
/* Shared: put a bid on the queue and wait for the engine's decision   */
/* ------------------------------------------------------------------ */

async function submitBid(bid) {
  const id = crypto.randomUUID();
  const entry = await redis.xadd('bidq', '*', 'id', id, 'bid', JSON.stringify(bid));
  log('queued', { ref: bid.ref, entry });

  const conn = await waiters.acquire();
  try {
    const hit = await conn.blpop(`reply:${id}`, REPLY_WAIT_MS / 1000);
    return hit ? JSON.parse(hit[1]) : null;
  } finally {
    waiters.release(conn);
  }
}

/* ------------------------------------------------------------------ */
/* House bidders (our own website)                                     */
/* ------------------------------------------------------------------ */

async function requireBidder(req, res, next) {
  const token = (req.headers.authorization || '').replace(/^Bearer /, '');
  const session = token && (await redis.get(`sess:${token}`));
  if (!session) return res.status(401).json({ error: 'sign_in' });
  req.bidder = JSON.parse(session); // { paddle, name, approved }
  if (!req.bidder.approved) return res.status(403).json({ error: 'not_approved' });
  next();
}

app.post('/api/lots/:lotNo/bids', requireBidder, async (req, res) => {
  const bid = {
    source: 'web',
    ref: `W-${crypto.randomBytes(4).toString('hex')}`,
    sale: SALE,
    lotNo: Number(req.params.lotNo),
    bidder: req.bidder.paddle,
    amount: Number(req.body.amount),
  };
  log('web bid received', { ref: bid.ref, lot: bid.lotNo, amt: bid.amount, bidder: bid.bidder });
  const t0 = Date.now();
  const reply = await submitBid(bid);
  if (!reply) return res.status(504).json({ error: 'no_reply' });
  log('web bid answered', { ref: bid.ref, disposition: reply.disposition, wait_ms: Date.now() - t0 });
  res.json(reply);
});

/* ------------------------------------------------------------------ */
/* Northway Connect v2, inbound                                        */
/* ------------------------------------------------------------------ */

function verifyConnect(req, res, next) {
  const want = crypto.createHmac('sha256', CONNECT_SECRET).update(req.rawBody).digest('hex');
  const got = String(req.headers['x-connect-signature'] || '');
  if (got.length !== want.length || !crypto.timingSafeEqual(Buffer.from(got), Buffer.from(want))) {
    return res.status(401).json({ error: 'signature' });
  }
  next();
}

// Sent once for each bidder when the Exchange approves them for the sale.
app.post('/connect/v2/bidders', verifyConnect, async (req, res) => {
  const { bidder, display_name: name } = req.body;
  await db.query(
    `INSERT INTO connect_bidders (sale_id, bidder, display_name, approved_at)
     VALUES ($1, $2, $3, now())
     ON CONFLICT (sale_id, bidder) DO UPDATE SET display_name = EXCLUDED.display_name`,
    [SALE, bidder, name]
  );
  log('connect bidder registered', { bidder });
  res.status(201).json({ bidder });
});

app.post('/connect/v2/bids', verifyConnect, async (req, res) => {
  const { bid_ref: ref, lot_no: lotNo, bidder, amount } = req.body;
  log('connect bid received', { ref, lot: lotNo, amt: amount, bidder });

  // ROS-88: the Exchange may send the same bid_ref again. Give the same answer.
  const prior = await redis.get(`connect:bid:${ref}`);
  if (prior) {
    log('connect bid answered from store', { ref });
    return res.json(JSON.parse(prior));
  }

  const known = await db.query(
    'SELECT 1 FROM connect_bidders WHERE sale_id = $1 AND bidder = $2',
    [SALE, bidder]
  );
  if (known.rowCount === 0) {
    return res.json({ bid_ref: ref, disposition: 'rejected', reason: 'unknown_bidder' });
  }

  const t0 = Date.now();
  const reply = await submitBid({
    source: 'exchange', ref, sale: SALE, lotNo, bidder, amount,
  });
  if (!reply) {
    log('connect bid no reply', { ref, wait_ms: Date.now() - t0 });
    return res.status(504).json({ error: 'no_reply' });
  }

  const body = { bid_ref: ref, disposition: reply.disposition };
  if (reply.reason) body.reason = reply.reason;
  await redis.set(`connect:bid:${ref}`, JSON.stringify(body), 'EX', REPLY_KEEP_S);
  log('connect bid answered', { ref, disposition: reply.disposition, wait_ms: Date.now() - t0 });
  res.json(body);
});

// The Exchange asks for this when it wants the whole position at once.
app.get('/connect/v2/sales/:sale/snapshot', async (req, res) => {
  const { rows } = await db.query(
    `SELECT lot_no, status, current_amount, next_bid(current_amount) AS asking,
            leader_source, leader_ref
       FROM lots WHERE sale_id = $1 ORDER BY lot_no`,
    [req.params.sale]
  );
  res.json({
    sale_id: req.params.sale,
    generated_at: new Date().toISOString(),
    lots: rows.map((r) => ({
      lot_no: r.lot_no,
      status: r.status,
      amount: Number(r.current_amount),
      asking: Number(r.asking),
      leader: r.leader_source === 'exchange' ? 'exchange' : 'saleroom',
      leader_ref: r.leader_source === 'exchange' ? r.leader_ref : null,
    })),
  });
});

app.get('/healthz', (_req, res) => res.send('ok'));

/* ------------------------------------------------------------------ */
/* Live feed to house bidders' browsers                                */
/* ------------------------------------------------------------------ */

const server = http.createServer(app);
const wss = new WebSocketServer({ server, path: '/live' });

wss.on('connection', async (sock) => {
  const { rows } = await db.query(
    `SELECT lot_no, status, current_amount, next_bid(current_amount) AS asking
       FROM lots WHERE sale_id = $1 AND status = 'open'`,
    [SALE]
  );
  sock.send(JSON.stringify({ type: 'hello', lots: rows }));
});

feed.subscribe('lotfeed');
feed.on('message', (_channel, raw) => {
  const ev = JSON.parse(raw);
  log('feed recv', { type: ev.type, lot: ev.lotNo, amt: ev.amount ?? '-' });
  const out = JSON.stringify({
    type: ev.type, lotNo: ev.lotNo, amount: ev.amount, asking: ev.asking, leader: ev.leaderSource,
  });
  for (const sock of wss.clients) {
    if (sock.readyState === sock.OPEN) sock.send(out);
  }
});

server.listen(8080, () => log('listening', { port: 8080 }));
```

## nginx.conf

[Open the file](inputs/nginx.conf) · CONF file, 2 KB

```
# ROST-WEB edge. Mounted into the nginx container by compose.production.yml
worker_processes auto;

events { worker_connections 2048; }

http {
    log_format rostrum '$msec edge "$request" $status rt=$request_time '
                       'up=$upstream_addr upst=$upstream_status uprt=$upstream_response_time '
                       'ref=$http_x_bid_ref';
    access_log /dev/stdout rostrum;

    upstream rostrum_gateway {
        server gateway-1:8080 max_fails=0;
        server gateway-2:8080 max_fails=0;
        keepalive 32;
    }

    map $http_upgrade $connection_upgrade { default upgrade; '' ''; }

    server {
        listen 443 ssl;
        http2 on;
        server_name bid.baggssquareauctions.com;
        ssl_certificate     /etc/nginx/certs/bid.crt;
        ssl_certificate_key /etc/nginx/certs/bid.key;

        proxy_http_version 1.1;
        proxy_set_header Host              $host;
        proxy_set_header X-Forwarded-For   $proxy_add_x_forwarded_for;
        proxy_set_header Connection        "";
        proxy_connect_timeout 1s;

        # House bidders
        location /api/ {
            proxy_pass http://rostrum_gateway;
            proxy_read_timeout 10s;
        }

        # Live feed
        location /live {
            proxy_pass http://rostrum_gateway;
            proxy_set_header Upgrade    $http_upgrade;
            proxy_set_header Connection $connection_upgrade;
            proxy_read_timeout 3600s;
        }

        # Northway Connect. ROS-97: if one gateway is stuck, go to the other
        # so that we answer inside the Exchange's 2.5 s.
        location /connect/ {
            proxy_pass http://rostrum_gateway;
            proxy_read_timeout 2s;
            proxy_next_upstream error timeout http_502 http_503 non_idempotent;
            proxy_next_upstream_tries 2;
        }
    }
}
```

## rehearsal-2026-06-11.log

[Open the file](inputs/rehearsal-2026-06-11.log) · log, 49 KB

```
# Rostrum 4.6.1, rehearsal of 11 June 2026, lots 207 to 217 (10:00 to 10:09 local).
# Collected from ROST-WEB and PODIUM with docker compose logs, joined and sorted on the time each line carries.
# edge lines are written when the request ends; $msec converted to UTC.
2026-06-11T14:00:03.114Z relay start seq=0
2026-06-11T14:00:04.271Z console listening port=7000
2026-06-11T14:01:02.415Z gateway-1 feed recv type=lot.opened lot=207 amt=200
2026-06-11T14:01:02.416Z gateway-2 feed recv type=lot.opened lot=207 amt=200
2026-06-11T14:01:02.497Z relay sent seq=1 type=lot.opened lot=207 status=200 attempt=1 ms=82
2026-06-11T14:01:03.810Z console open lot=207 start=200
2026-06-11T14:01:03.813Z console publish type=lot.opened lot=207 amt=200
2026-06-11T14:01:03.815Z console feed recv type=lot.opened lot=207 amt=200
2026-06-11T14:01:08.902Z gateway-1 web bid received ref=W-3966ef02 lot=207 amt=225 bidder=W-2017
2026-06-11T14:01:08.904Z gateway-1 queued ref=W-3966ef02 entry=1781186468904-0
2026-06-11T14:01:08.906Z engine take entry=1781186468904-0 ref=W-3966ef02
2026-06-11T14:01:08.909Z engine read ref=W-3966ef02 lot=207 status=open current=200.00 asking=225.00
2026-06-11T14:01:08.918Z engine commit ref=W-3966ef02 lot=207 amt=225 reason=-
2026-06-11T14:01:08.922Z gateway-1 feed recv type=lot.price lot=207 amt=225
2026-06-11T14:01:08.922Z gateway-2 feed recv type=lot.price lot=207 amt=225
2026-06-11T14:01:08.923Z gateway-1 web bid answered ref=W-3966ef02 disposition=accepted wait_ms=21
2026-06-11T14:01:08.925Z edge "POST /api/lots/207/bids HTTP/2.0" 200 rt=0.024 up=172.18.0.5:8080 upst=200 uprt=0.022 ref=-
2026-06-11T14:01:09.012Z relay sent seq=2 type=lot.price lot=207 status=200 attempt=1 ms=91
2026-06-11T14:01:10.321Z console feed recv type=lot.price lot=207 amt=225
2026-06-11T14:01:13.387Z gateway-1 feed recv type=lot.price lot=207 amt=250
2026-06-11T14:01:13.388Z gateway-2 feed recv type=lot.price lot=207 amt=250
2026-06-11T14:01:13.473Z relay sent seq=3 type=lot.price lot=207 status=200 attempt=1 ms=86
2026-06-11T14:01:14.777Z console floor-bid lot=207 paddle=131 amt=250 current=225.00 asking=250.00
2026-06-11T14:01:14.784Z console floor-bid written lot=207 paddle=131 amt=250
2026-06-11T14:01:14.784Z console publish type=lot.price lot=207 amt=250
2026-06-11T14:01:14.788Z console feed recv type=lot.price lot=207 amt=250
2026-06-11T14:01:17.684Z gateway-2 connect bid received ref=NX-7E41C2 lot=207 amt=275 bidder=90-1187
2026-06-11T14:01:17.688Z gateway-2 queued ref=NX-7E41C2 entry=1781186477688-0
2026-06-11T14:01:17.690Z engine take entry=1781186477688-0 ref=NX-7E41C2
2026-06-11T14:01:17.693Z engine read ref=NX-7E41C2 lot=207 status=open current=250.00 asking=275.00
2026-06-11T14:01:17.702Z engine commit ref=NX-7E41C2 lot=207 amt=275 reason=-
2026-06-11T14:01:17.705Z gateway-2 feed recv type=lot.price lot=207 amt=275
2026-06-11T14:01:17.706Z gateway-1 feed recv type=lot.price lot=207 amt=275
2026-06-11T14:01:17.708Z gateway-2 connect bid answered ref=NX-7E41C2 disposition=accepted wait_ms=20
2026-06-11T14:01:17.709Z edge "POST /connect/v2/bids HTTP/1.1" 200 rt=0.026 up=172.18.0.6:8080 upst=200 uprt=0.025 ref=NX-7E41C2
2026-06-11T14:01:17.795Z relay sent seq=4 type=lot.price lot=207 status=200 attempt=1 ms=90
2026-06-11T14:01:19.106Z console feed recv type=lot.price lot=207 amt=275
2026-06-11T14:01:22.204Z gateway-2 feed recv type=lot.price lot=207 amt=300
2026-06-11T14:01:22.206Z gateway-1 feed recv type=lot.price lot=207 amt=300
2026-06-11T14:01:22.295Z relay sent seq=5 type=lot.price lot=207 status=200 attempt=1 ms=90
2026-06-11T14:01:23.595Z console floor-bid lot=207 paddle=131 amt=300 current=275.00 asking=300.00
2026-06-11T14:01:23.602Z console floor-bid written lot=207 paddle=131 amt=300
2026-06-11T14:01:23.602Z console publish type=lot.price lot=207 amt=300
2026-06-11T14:01:23.606Z console feed recv type=lot.price lot=207 amt=300
2026-06-11T14:01:30.023Z gateway-1 feed recv type=lot.fair_warning lot=207 amt=-
2026-06-11T14:01:30.023Z relay skip type=lot.fair_warning lot=207
2026-06-11T14:01:30.024Z gateway-2 feed recv type=lot.fair_warning lot=207 amt=-
2026-06-11T14:01:31.420Z console publish type=lot.fair_warning lot=207 amt=-
2026-06-11T14:01:31.425Z console feed recv type=lot.fair_warning lot=207 amt=-
2026-06-11T14:01:33.219Z gateway-2 feed recv type=lot.sold lot=207 amt=300
2026-06-11T14:01:33.220Z gateway-1 feed recv type=lot.sold lot=207 amt=300
2026-06-11T14:01:33.304Z relay sent seq=6 type=lot.sold lot=207 status=200 attempt=1 ms=84
2026-06-11T14:01:34.612Z console hammer lot=207
2026-06-11T14:01:34.617Z console publish type=lot.sold lot=207 amt=300
2026-06-11T14:01:34.622Z console feed recv type=lot.sold lot=207 amt=300
2026-06-11T14:01:45.164Z gateway-2 feed recv type=lot.opened lot=208 amt=500
2026-06-11T14:01:45.166Z gateway-1 feed recv type=lot.opened lot=208 amt=500
2026-06-11T14:01:45.249Z relay sent seq=7 type=lot.opened lot=208 status=200 attempt=1 ms=84
2026-06-11T14:01:46.560Z console open lot=208 start=500
2026-06-11T14:01:46.563Z console publish type=lot.opened lot=208 amt=500
2026-06-11T14:01:46.566Z console feed recv type=lot.opened lot=208 amt=500
2026-06-11T14:01:50.744Z gateway-1 feed recv type=lot.price lot=208 amt=550
2026-06-11T14:01:50.744Z gateway-2 feed recv type=lot.price lot=208 amt=550
2026-06-11T14:01:50.831Z relay sent seq=8 type=lot.price lot=208 status=200 attempt=1 ms=88
2026-06-11T14:01:52.133Z console floor-bid lot=208 paddle=128 amt=550 current=500.00 asking=550.00
2026-06-11T14:01:52.140Z console floor-bid written lot=208 paddle=128 amt=550
2026-06-11T14:01:52.140Z console publish type=lot.price lot=208 amt=550
2026-06-11T14:01:52.145Z console feed recv type=lot.price lot=208 amt=550
2026-06-11T14:01:55.357Z gateway-1 connect bid received ref=NX-7E42A9 lot=208 amt=600 bidder=71-0093
2026-06-11T14:01:55.361Z gateway-1 queued ref=NX-7E42A9 entry=1781186515361-0
2026-06-11T14:01:55.363Z engine take entry=1781186515361-0 ref=NX-7E42A9
2026-06-11T14:01:55.366Z engine read ref=NX-7E42A9 lot=208 status=open current=550.00 asking=600.00
2026-06-11T14:01:55.375Z engine commit ref=NX-7E42A9 lot=208 amt=600 reason=-
2026-06-11T14:01:55.379Z gateway-1 feed recv type=lot.price lot=208 amt=600
2026-06-11T14:01:55.379Z gateway-2 feed recv type=lot.price lot=208 amt=600
2026-06-11T14:01:55.381Z gateway-1 connect bid answered ref=NX-7E42A9 disposition=accepted wait_ms=20
2026-06-11T14:01:55.382Z edge "POST /connect/v2/bids HTTP/1.1" 200 rt=0.026 up=172.18.0.5:8080 upst=200 uprt=0.025 ref=NX-7E42A9
2026-06-11T14:01:55.464Z relay sent seq=9 type=lot.price lot=208 status=200 attempt=1 ms=86
2026-06-11T14:01:56.778Z console feed recv type=lot.price lot=208 amt=600
2026-06-11T14:02:01.447Z gateway-2 web bid received ref=W-0f70f68f lot=208 amt=650 bidder=W-2031
2026-06-11T14:02:01.449Z gateway-2 queued ref=W-0f70f68f entry=1781186521449-0
2026-06-11T14:02:01.451Z engine take entry=1781186521449-0 ref=W-0f70f68f
2026-06-11T14:02:01.454Z engine read ref=W-0f70f68f lot=208 status=open current=600.00 asking=650.00
2026-06-11T14:02:01.463Z engine commit ref=W-0f70f68f lot=208 amt=650 reason=-
2026-06-11T14:02:01.466Z gateway-1 feed recv type=lot.price lot=208 amt=650
2026-06-11T14:02:01.467Z gateway-2 feed recv type=lot.price lot=208 amt=650
2026-06-11T14:02:01.468Z gateway-2 web bid answered ref=W-0f70f68f disposition=accepted wait_ms=21
2026-06-11T14:02:01.470Z edge "POST /api/lots/208/bids HTTP/2.0" 200 rt=0.024 up=172.18.0.6:8080 upst=200 uprt=0.022 ref=-
2026-06-11T14:02:01.550Z relay sent seq=10 type=lot.price lot=208 status=200 attempt=1 ms=84
2026-06-11T14:02:02.866Z console feed recv type=lot.price lot=208 amt=650
2026-06-11T14:02:05.813Z gateway-2 feed recv type=lot.price lot=208 amt=700
2026-06-11T14:02:05.814Z gateway-1 feed recv type=lot.price lot=208 amt=700
2026-06-11T14:02:05.898Z relay sent seq=11 type=lot.price lot=208 status=200 attempt=1 ms=84
2026-06-11T14:02:07.204Z console floor-bid lot=208 paddle=128 amt=700 current=650.00 asking=700.00
2026-06-11T14:02:07.211Z console floor-bid written lot=208 paddle=128 amt=700
2026-06-11T14:02:07.211Z console publish type=lot.price lot=208 amt=700
2026-06-11T14:02:07.215Z console feed recv type=lot.price lot=208 amt=700
2026-06-11T14:02:11.092Z gateway-1 web bid received ref=W-148abfcc lot=208 amt=750 bidder=W-2031
2026-06-11T14:02:11.094Z gateway-1 queued ref=W-148abfcc entry=1781186531094-0
2026-06-11T14:02:11.096Z engine take entry=1781186531094-0 ref=W-148abfcc
2026-06-11T14:02:11.099Z engine read ref=W-148abfcc lot=208 status=open current=700.00 asking=750.00
2026-06-11T14:02:11.108Z engine commit ref=W-148abfcc lot=208 amt=750 reason=-
2026-06-11T14:02:11.110Z gateway-1 feed recv type=lot.price lot=208 amt=750
2026-06-11T14:02:11.110Z gateway-2 feed recv type=lot.price lot=208 amt=750
2026-06-11T14:02:11.113Z gateway-1 web bid answered ref=W-148abfcc disposition=accepted wait_ms=21
2026-06-11T14:02:11.115Z edge "POST /api/lots/208/bids HTTP/2.0" 200 rt=0.024 up=172.18.0.5:8080 upst=200 uprt=0.022 ref=-
2026-06-11T14:02:11.198Z relay sent seq=12 type=lot.price lot=208 status=200 attempt=1 ms=87
2026-06-11T14:02:12.513Z console feed recv type=lot.price lot=208 amt=750
2026-06-11T14:02:16.302Z gateway-1 feed recv type=lot.fair_warning lot=208 amt=-
2026-06-11T14:02:16.303Z relay skip type=lot.fair_warning lot=208
2026-06-11T14:02:16.304Z gateway-2 feed recv type=lot.fair_warning lot=208 amt=-
2026-06-11T14:02:17.700Z console publish type=lot.fair_warning lot=208 amt=-
2026-06-11T14:02:17.704Z console feed recv type=lot.fair_warning lot=208 amt=-
2026-06-11T14:02:19.548Z gateway-1 feed recv type=lot.sold lot=208 amt=750
2026-06-11T14:02:19.550Z gateway-2 feed recv type=lot.sold lot=208 amt=750
2026-06-11T14:02:19.632Z relay sent seq=13 type=lot.sold lot=208 status=200 attempt=1 ms=83
2026-06-11T14:02:20.941Z console hammer lot=208
2026-06-11T14:02:20.946Z console publish type=lot.sold lot=208 amt=750
2026-06-11T14:02:20.951Z console feed recv type=lot.sold lot=208 amt=750
2026-06-11T14:02:27.090Z gateway-2 feed recv type=lot.opened lot=209 amt=900
2026-06-11T14:02:27.091Z gateway-1 feed recv type=lot.opened lot=209 amt=900
2026-06-11T14:02:27.179Z relay sent seq=14 type=lot.opened lot=209 status=200 attempt=1 ms=89
2026-06-11T14:02:28.485Z console open lot=209 start=900
2026-06-11T14:02:28.488Z console publish type=lot.opened lot=209 amt=900
2026-06-11T14:02:28.490Z console feed recv type=lot.opened lot=209 amt=900
2026-06-11T14:02:31.673Z gateway-2 feed recv type=lot.price lot=209 amt=950
2026-06-11T14:02:31.675Z gateway-1 feed recv type=lot.price lot=209 amt=950
2026-06-11T14:02:31.758Z relay sent seq=15 type=lot.price lot=209 status=200 attempt=1 ms=84
2026-06-11T14:02:33.064Z console floor-bid lot=209 paddle=117 amt=950 current=900.00 asking=950.00
2026-06-11T14:02:33.071Z console floor-bid written lot=209 paddle=117 amt=950
2026-06-11T14:02:33.071Z console publish type=lot.price lot=209 amt=950
2026-06-11T14:02:33.074Z console feed recv type=lot.price lot=209 amt=950
2026-06-11T14:02:35.218Z gateway-2 feed recv type=lot.price lot=209 amt=1000
2026-06-11T14:02:35.219Z gateway-1 feed recv type=lot.price lot=209 amt=1000
2026-06-11T14:02:35.308Z relay sent seq=16 type=lot.price lot=209 status=200 attempt=1 ms=90
2026-06-11T14:02:36.608Z console floor-bid lot=209 paddle=140 amt=1000 current=950.00 asking=1000.00
2026-06-11T14:02:36.615Z console floor-bid written lot=209 paddle=140 amt=1000
2026-06-11T14:02:36.615Z console publish type=lot.price lot=209 amt=1000
2026-06-11T14:02:36.619Z console feed recv type=lot.price lot=209 amt=1000
2026-06-11T14:02:38.021Z gateway-1 feed recv type=lot.price lot=209 amt=1100
2026-06-11T14:02:38.021Z gateway-2 feed recv type=lot.price lot=209 amt=1100
2026-06-11T14:02:38.107Z relay sent seq=17 type=lot.price lot=209 status=200 attempt=1 ms=86
2026-06-11T14:02:39.411Z console floor-bid lot=209 paddle=117 amt=1100 current=1000.00 asking=1100.00

… (the rest is in the original file)
```

## relay.js

[Open the file](inputs/relay.js) · JavaScript code, 3 KB

```
'use strict';
/*
 * Rostrum 4.6.1 - Northway Connect v2, outbound
 * Listens to the lot feed and posts what the Exchange needs to know.
 * One container.
 *
 * Maintainer: T. Wood                                   last change 2026-06-02
 */
const Redis = require('ioredis');

const SALE = process.env.SALE_ID;
const CONNECT_URL = process.env.CONNECT_URL;
const CONNECT_TOKEN = process.env.CONNECT_TOKEN;
const RELAY_TIMEOUT_MS = Number(process.env.RELAY_TIMEOUT_MS || 1500);
const BACKOFF_MS = [500, 1000];

const feed = new Redis(process.env.REDIS_URL);

function log(msg, fields = {}) {
  const kv = Object.entries(fields).map(([k, v]) => `${k}=${v}`).join(' ');
  console.log(`${new Date().toISOString()} relay ${msg} ${kv}`.trim());
}
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

// our event type -> Connect v2 event type
const TYPES = {
  'lot.opened': 'lot.opened',
  'lot.price': 'lot.price',
  'lot.sold': 'lot.sold',
  'lot.passed': 'lot.passed',
};

let seq = 0;
const waiting = [];
let busy = false;

function toConnect(ev) {
  return {
    seq: ++seq,
    type: TYPES[ev.type],
    lot_no: ev.lotNo,
    amount: ev.amount,
    asking: ev.asking,
    leader: ev.leaderSource && (ev.leaderSource === 'exchange' ? 'exchange' : 'saleroom'),
    leader_ref: ev.leaderSource === 'exchange' ? ev.leaderRef : undefined,
    outbid_ref: ev.outbidRef,
    occurred_at: ev.occurredAt,
  };
}

async function post(body) {
  const res = await fetch(`${CONNECT_URL}/v2/sales/${SALE}/events`, {
    method: 'POST',
    headers: { 'content-type': 'application/json', authorization: `Bearer ${CONNECT_TOKEN}` },
    body: JSON.stringify(body),
    signal: AbortSignal.timeout(RELAY_TIMEOUT_MS),
  });
  if (!res.ok) throw new Error(`status ${res.status}`);
  return res.status;
}

async function deliver(body) {
  const t0 = Date.now();
  for (let attempt = 1; ; attempt++) {
    try {
      const status = await post(body);
      log('sent', { seq: body.seq, type: body.type, lot: body.lot_no, status, attempt, ms: Date.now() - t0 });
      return;
    } catch (err) {
      log('send failed', { seq: body.seq, attempt, err: err.message });
      if (attempt > BACKOFF_MS.length) {
        log('giving up', { seq: body.seq, type: body.type, lot: body.lot_no });
        return;
      }
      await sleep(BACKOFF_MS[attempt - 1]);
    }
  }
}

async function pump() {
  if (busy) return;
  busy = true;
  while (waiting.length) {
    const ev = waiting.shift();
    if (!TYPES[ev.type]) {
      log('skip', { type: ev.type, lot: ev.lotNo });
      continue;
    }
    await deliver(toConnect(ev));
  }
  busy = false;
}

feed.subscribe('lotfeed', () => log('start', { seq }));
feed.on('message', (_channel, raw) => {
  waiting.push(JSON.parse(raw));
  pump();
});
```

## schema.sql

[Open the file](inputs/schema.sql) · SQL code, 2 KB

```
-- Rostrum 4.6 schema, sale-day tables only.
-- pg_dump --schema-only, trimmed by hand. T. Wood, 8 June 2026
-- PostgreSQL 16, default_transaction_isolation = 'read committed'

CREATE TABLE lots (
    id             bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    sale_id        text          NOT NULL,
    lot_no         integer       NOT NULL,
    title          text          NOT NULL,
    status         text          NOT NULL DEFAULT 'waiting'
                   CHECK (status IN ('waiting', 'open', 'sold', 'passed')),
    current_amount numeric(10,2) NOT NULL DEFAULT 0,
    leader_source  text          CHECK (leader_source IN ('floor', 'web', 'exchange')),
    leader_ref     text,
    leader_bidder  text,
    opened_at      timestamptz,
    hammer_at      timestamptz,
    updated_at     timestamptz   NOT NULL DEFAULT now(),
    UNIQUE (sale_id, lot_no)
);

CREATE TABLE bids (
    id         bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    lot_id     bigint        NOT NULL REFERENCES lots (id),
    source     text          NOT NULL CHECK (source IN ('floor', 'web', 'exchange')),
    bid_ref    text,
    bidder     text          NOT NULL,
    amount     numeric(10,2) NOT NULL,
    voided     boolean       NOT NULL DEFAULT false,
    created_at timestamptz   NOT NULL DEFAULT now()
);
CREATE INDEX bids_lot_idx ON bids (lot_id, id);
CREATE INDEX bids_ref_idx ON bids (bid_ref);

CREATE TABLE connect_bidders (
    sale_id      text        NOT NULL,
    bidder       text        NOT NULL,
    display_name text,
    approved_at  timestamptz NOT NULL,
    PRIMARY KEY (sale_id, bidder)
);

-- Bidding steps as printed in the Terms of Sale, paragraph 6.
CREATE FUNCTION next_bid(cur numeric) RETURNS numeric LANGUAGE sql IMMUTABLE AS $$
  SELECT cur + CASE
    WHEN cur <   100 THEN   10
    WHEN cur <   500 THEN   25
    WHEN cur <  1000 THEN   50
    WHEN cur <  2000 THEN  100
    WHEN cur <  5000 THEN  250
    WHEN cur < 10000 THEN  500
    ELSE 1000
  END
$$;
```
