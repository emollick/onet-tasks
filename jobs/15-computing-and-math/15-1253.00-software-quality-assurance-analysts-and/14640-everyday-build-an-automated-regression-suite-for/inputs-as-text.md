# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## YardTicket\_Posting\_Rules\_3.4.docx

[Open the file](inputs/YardTicket_Posting_Rules_3.4.docx) · Word document, 39 KB

Version 3.4, 12 May 2026. Owner: Judy Thomas. Applies to the posting engine (posting.py) and its database. The scale screen, pay window, printing and camera have their own documents.

#### 1. Opening a ticket

**R-01** A ticket is opened for a customer on file. An unknown customer is refused (E-CUSTOMER), and so is a customer on hold (E-HOLD).

**R-02** A truck is optional. If one is given it must be on file for that same customer, otherwise E-TRUCK.

**R-03** Ticket numbers run in sequence with no gaps: prefix, hyphen, six digits. A refused opening does not use up a number. The number of a voided ticket is never used again.

#### 2. Weights and deductions

**R-04** Weights are whole pounds and not negative. The truck scale (T) reads in 20 lb divisions up to 160,000 lb. The floor scale (F) reads in 1 lb divisions up to 5,000 lb. Capacity applies to the gross; a gross equal to capacity is good. Gross must be more than tare. Anything else is E-WEIGHT.

**R-05** On the truck scale, if no tare is entered, the stored tare of the ticket’s truck is used, provided it was taken no more than 90 days before the day the ticket was opened. Day 90 is good, day 91 is not. A stored tare that is too old, or no truck on the ticket, is E-TARE. An entered tare always wins over the stored one. On the floor scale the tare must be entered (0 is allowed), otherwise E-TARE.

**R-06** A line may carry one deduction. PCT is a percent of gross less tare, from 0.5 to 50 in steps of 0.5. LB is a whole number of pounds, 1 or more. Either way at least 1 lb of net must be left. Anything else is E-DEDUCT.

**R-07** A percent deduction is rounded to the nearest whole pound, and an exact half pound goes up. The deduction is rounded, not the net.

**R-08** Net = gross less tare less deduction. Lines can be added only to an open ticket (E-STATUS) and only for an active commodity (E-COMMODITY).

#### 3. Pricing

**R-09** Prices are per pound (LB), hundredweight of 100 lb (CWT), net ton of 2,000 lb (NT) or gross ton of 2,240 lb (GT), as set on the commodity.

**R-10** The price is the newest one effective on or before the day the ticket was opened, even if it is posted on a later day. The customer’s own price group is looked at first. STD is used only when that group has no price in effect for the commodity; a newer STD price does not override an older group price. No price at all is E-PRICE.

**R-11** Each line is extended and rounded to the nearest cent, half a cent going up. The ticket total is the sum of the rounded lines.

#### 4. Paying

**R-12** Pay methods are CASH, CHECK and ACH (E-PAYMETHOD otherwise).

**R-13** If any line on the ticket is a restricted commodity, the customer must have an ID number and expiry date on file, whatever the pay method. An ID that expires on the day the ticket was opened is still good. Otherwise E-ID.

**R-14** Cash limits: \$1,000.00 for any ticket, and \$100.00 for the whole ticket if any line is restricted. The limit is checked against the ticket total before cash rounding. A total equal to the limit may be paid in cash. Over it is E-CASHLIMIT.

**R-15** New in 3.4. Cash payouts are rounded to the nearest \$0.05: 1 and 2 cents go down, 3 and 4 go up. The ticket keeps the exact total, the rounding (payout less total, so it can be negative) and the payout. Check and ACH pay the exact total with rounding 0.

**R-16** A cash payout may take the drawer to exactly zero but not below. Not enough cash is E-DRAWER.

#### 5. What posting writes

**R-17** Only an open ticket (E-STATUS) with at least one line (E-EMPTY) can be posted. Posting sets the ticket to POSTED with time, user and pay method; writes price and extension on each line; writes one RECEIPT inventory move per line for the net weight and adds it to on hand; writes one PAID payment for the payout; takes a cash payout out of the drawer; and writes one POST row to the audit log.

**R-18** A refused request of any kind leaves every table exactly as it was.

#### 6. Voiding

**R-19** Only a posted ticket can be voided (E-STATUS), only on the calendar day it was posted (E-VOIDDAY), and only with a reason that is not blank (E-REASON).

**R-20** A void writes one VOID inventory move per line for minus the net weight and takes it off on hand, marks the payment VOID, puts the cash that was paid out back in the drawer, sets the ticket to VOID with time, user and reason, and writes one VOID row to the audit log. Nothing is deleted, and the payment amount and the ticket’s lines and figures stay as they were. On hand may go below zero if the material has already shipped.

**R-21** At all times, for every commodity, on hand equals opening plus the sum of its moves; and the drawer balance equals opening less the sum of cash payments with status PAID.

#### 7. Refusal codes

A refusal is raised as TicketError and the code is in .code. The codes are fixed; the message text can change between builds. When a request breaks more than one rule, any one of the codes that apply may come back.

| **Code**                                                   | **Function**                       | **Rule**                                                 |
|------------------------------------------------------------|------------------------------------|----------------------------------------------------------|
| E-CUSTOMER, E-HOLD, E-TRUCK                                | open_ticket                        | R-01, R-02                                               |
| E-COMMODITY, E-SCALE, E-WEIGHT, E-TARE, E-DEDUCT           | add_line                           | R-04 to R-08. E-SCALE is a scale code other than T or F. |
| E-EMPTY, E-PAYMETHOD, E-ID, E-PRICE, E-CASHLIMIT, E-DRAWER | post_ticket                        | R-10, R-12 to R-17                                       |
| E-REASON, E-VOIDDAY                                        | void_ticket                        | R-19                                                     |
| E-STATUS                                                   | add_line, post_ticket, void_ticket | R-08, R-17, R-19                                         |
| E-TICKET                                                   | add_line, post_ticket, void_ticket | No ticket with that id                                   |

#### 8. Changes from 3.3

| **Rule**   | **Change**                                                                                                           |
|------------|----------------------------------------------------------------------------------------------------------------------|
| R-15       | New. Cash payouts rounded to the nickel now that pennies are no longer being made. 3.3 paid the exact total in cash. |
| R-14       | Wording added: limit is checked before cash rounding. The limits themselves have not changed.                        |
| All others | No change to the rules. Where 3.3 did not follow them, see the tracker for the fixes in 3.4.                         |

## baseline\_3.3\_tickets.csv

[Open the file](inputs/baseline_3.3_tickets.csv) · CSV table, 9 KB

| ticket\_no | opened\_at | posted\_at | posted\_by | customer\_id | truck\_id | pay\_method | line | commodity | scale | gross\_lb | tare\_entered | tare\_used | ded\_type | ded\_value | ded\_lb |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BIM-26-004418 | 2026-03-23 07:42 | 2026-03-23 08:05 | sstephens | 1004 | OVW-1 | CHECK | 1 | HMS1 | T | 68340 |   | 31480 |   |   | 0 |
| BIM-26-004419 | 2026-03-23 09:16 | 2026-03-23 09:24 | sstephens | 1055 |   | CASH | 1 | ALCAN | F | 143 | 6 | 6 |   |   | 0 |
| BIM-26-004419 | 2026-03-23 09:16 | 2026-03-23 09:24 | sstephens | 1055 |   | CASH | 2 | BRS | F | 38 | 2 | 2 |   |   | 0 |
| BIM-26-004420 | 2026-03-23 13:30 | 2026-03-23 13:52 | sstephens | 1017 | SAP-1 | CHECK | 1 | SHRED | T | 21460 |   | 12340 | PCT | 3.5 | 319 |
| BIM-26-004420 | 2026-03-23 13:30 | 2026-03-23 13:52 | sstephens | 1017 | SAP-1 | CHECK | 2 | LEADBT | F | 1284 | 48 | 48 |   |   | 0 |
| BIM-26-004421 | 2026-03-24 10:11 | 2026-03-24 10:30 | fsoto | 1011 | MRM-1 | ACH | 1 | PS | T | 27920 |   | 14760 |   |   | 0 |
| BIM-26-004421 | 2026-03-24 10:11 | 2026-03-24 10:30 | fsoto | 1011 | MRM-1 | ACH | 2 | ALEXT | F | 612 | 44 | 44 | LB | 12 | 12 |
| BIM-26-004422 | 2026-03-24 11:47 | 2026-03-24 11:55 | fsoto | 1061 |   | CASH | 1 | ALCAN | F | 96 | 4 | 4 | PCT | 5 | 4 |
| BIM-26-004423 | 2026-03-25 15:20 | 2026-03-25 15:41 | sstephens | 1030 | ERC-1 | CASH | 1 | SHRED | T | 14860 |   | 10880 | PCT | 4 | 159 |
| BIM-26-004424 | 2026-03-26 08:33 | 2026-03-26 08:46 | sstephens | 1023 |   | CHECK | 1 | CU2 | F | 218 | 11 | 11 |   |   | 0 |
| BIM-26-004424 | 2026-03-26 08:33 | 2026-03-26 08:46 | sstephens | 1023 |   | CHECK | 2 | BRS | F | 164 | 11 | 11 | LB | 7 | 7 |
| BIM-26-004425 | 2026-03-26 12:05 | 2026-03-26 12:28 | fsoto | 1004 | OVW-2 | CHECK | 1 | SHRED | T | 61220 |   | 28960 | PCT | 6.5 | 2096 |
| BIM-26-004426 | 2026-03-27 09:50 | 2026-03-27 09:58 | sstephens | 1058 |   | CASH | 1 | CU1 | F | 19 | 1 | 1 |   |   | 0 |
| BIM-26-004427 | 2026-03-27 13:14 | 2026-03-27 13:37 | sstephens | 1066 | STP-12 | CHECK | 1 | CAST | T | 29780 |   | 21160 |   |   | 0 |
| BIM-26-004427 | 2026-03-27 13:14 | 2026-03-27 13:37 | sstephens | 1066 | STP-12 | CHECK | 2 | HMS2 | T | 26340 | 21160 | 21160 |   |   | 0 |
| BIM-26-004428 | 2026-03-28 08:21 | 2026-03-28 08:29 | fsoto | 1055 |   | CASH | 1 | ALEXT | F | 87 | 5 | 5 |   |   | 0 |
| BIM-26-004428 | 2026-03-28 08:21 | 2026-03-28 08:29 | fsoto | 1055 |   | CASH | 2 | ALCAN | F | 61 | 4 | 4 |   |   | 0 |
| BIM-26-004428 | 2026-03-28 08:21 | 2026-03-28 08:29 | fsoto | 1055 |   | CASH | 3 | SS304 | F | 44 | 5 | 5 |   |   | 0 |
| BIM-26-004429 | 2026-03-30 10:02 | 2026-03-30 10:26 | sstephens | 1036 | WES-3 | ACH | 1 | INSWR | F | 846 | 52 | 52 | PCT | 2.5 | 19 |
| BIM-26-004429 | 2026-03-30 10:02 | 2026-03-30 10:26 | sstephens | 1036 | WES-3 | ACH | 2 | CU1 | F | 377 | 52 | 52 |   |   | 0 |
| BIM-26-004430 | 2026-03-31 16:38 | 2026-04-01 07:12 | sstephens | 1070 | NDL-1 | CHECK | 1 | HMS1 | T | 71080 |   | 32640 | PCT | 1.5 | 576 |
| BIM-26-004431 | 2026-04-01 09:25 | 2026-04-01 09:49 | sstephens | 1017 | SAP-1 | CASH | 1 | HMS2 | T | 17940 |   | 12340 | LB | 160 | 160 |
| BIM-26-004432 | 2026-04-01 14:07 | 2026-04-01 14:14 | fsoto | 1061 |   | CASH | 1 | BRS | F | 27 | 1 | 1 |   |   | 0 |
| BIM-26-004432 | 2026-04-01 14:07 | 2026-04-01 14:14 | fsoto | 1061 |   | CASH | 2 | SS304 | F | 73 | 5 | 5 |   |   | 0 |
| BIM-26-004433 | 2026-04-02 11:36 | 2026-04-02 11:58 | fsoto | 1030 | ERC-1 | CASH | 1 | SHRED | T | 13720 |   | 10880 | PCT | 5 | 142 |
| BIM-26-004433 | 2026-04-02 11:36 | 2026-04-02 11:58 | fsoto | 1030 | ERC-1 | CASH | 2 | ALEXT | F | 131 | 12 | 12 |   |   | 0 |
| BIM-26-004434 | 2026-04-02 13:44 | 2026-04-02 14:10 | sstephens | 1004 | OVW-1 | CHECK | 1 | RAIL | T | 57660 |   | 31480 |   |   | 0 |
| BIM-26-004435 | 2026-04-03 08:18 | 2026-04-03 08:40 | sstephens | 1011 | MRM-1 | ACH | 1 | SHRED | T | 22480 |   | 14760 | PCT | 2.5 | 193 |
| BIM-26-004435 | 2026-04-03 08:18 | 2026-04-03 08:40 | sstephens | 1011 | MRM-1 | ACH | 2 | HMS1 | T | 18860 | 14760 | 14760 |   |   | 0 |
| BIM-26-004436 | 2026-04-04 09:05 | 2026-04-04 09:13 | fsoto | 1055 |   | CASH | 1 | ALCAN | F | 212 | 8 | 8 | PCT | 7.5 | 15 |
| BIM-26-004437 | 2026-04-06 10:40 | 2026-04-06 10:52 | sstephens | 1023 |   | CASH | 1 | CU2 | F | 23 | 1 | 1 |   |   | 0 |
| BIM-26-004438 | 2026-04-06 14:22 | 2026-04-06 14:49 | sstephens | 1004 | OVW-2 | CHECK | 1 | HMS1 | T | 52180 |   | 28960 |   |   | 0 |
| BIM-26-004438 | 2026-04-06 14:22 | 2026-04-06 14:49 | sstephens | 1004 | OVW-2 | CHECK | 2 | HMS1 | T | 45900 | 28960 | 28960 | PCT | 3 | 508 |
| BIM-26-004439 | 2026-04-06 15:26 | 2026-04-06 15:38 | sstephens | 1004 | OVW-2 | CHECK | 1 | HMS1 | T | 52180 |   | 28960 |   |   | 0 |
| BIM-26-004440 | 2026-04-07 12:13 | 2026-04-07 12:20 | fsoto | 1058 |   | CASH | 1 | BRS | F | 66 | 3 | 3 |   |   | 0 |
| BIM-26-004440 | 2026-04-07 12:13 | 2026-04-07 12:20 | fsoto | 1058 |   | CASH | 2 | ALCAN | F | 48 | 4 | 4 |   |   | 0 |
| BIM-26-004441 | 2026-04-07 15:31 | 2026-04-07 15:50 | fsoto | 1017 | SAP-1 | CHECK | 1 | LEADBT | F | 2166 | 94 | 94 |   |   | 0 |
| BIM-26-004441 | 2026-04-07 15:31 | 2026-04-07 15:50 | fsoto | 1017 | SAP-1 | CHECK | 2 | SS304 | F | 208 | 12 | 12 |   |   | 0 |
| BIM-26-004442 | 2026-04-08 07:55 | 2026-04-08 08:21 | sstephens | 1070 | NDL-2 | CHECK | 1 | PS | T | 63460 |   | 30900 | LB | 420 | 420 |
| BIM-26-004442 | 2026-04-08 07:55 | 2026-04-08 08:21 | sstephens | 1070 | NDL-2 | CHECK | 2 | CAST | T | 38240 | 30900 | 30900 |   |   | 0 |
| BIM-26-004443 | 2026-04-08 13:08 | 2026-04-08 13:33 | sstephens | 1036 | WES-3 | ACH | 1 | INSWR | F | 1262 | 52 | 52 | PCT | 4.5 | 54 |
| BIM-26-004444 | 2026-04-09 10:27 | 2026-04-09 10:34 | fsoto | 1061 |   | CASH | 1 | ALEXT | F | 61 | 5 | 5 | LB | 3 | 3 |
| BIM-26-004444 | 2026-04-09 10:27 | 2026-04-09 10:34 | fsoto | 1061 |   | CASH | 2 | ALCAN | F | 39 | 4 | 4 |   |   | 0 |
| BIM-26-004445 | 2026-04-09 14:15 | 2026-04-09 14:37 | sstephens | 1066 | STP-12 | CHECK | 1 | SHRED | T | 31620 |   | 21160 | PCT | 8 | 836 |
| BIM-26-004446 | 2026-04-10 09:44 | 2026-04-10 10:05 | sstephens | 1030 | ERC-1 | CASH | 1 | CAST | T | 13560 |   | 10880 |   |   | 0 |
| BIM-26-004447 | 2026-04-11 08:37 | 2026-04-11 08:45 | fsoto | 1055 |   | CASH | 1 | CU1 | F | 12 | 0 | 0 |   |   | 0 |
| BIM-26-004447 | 2026-04-11 08:37 | 2026-04-11 08:45 | fsoto | 1055 |   | CASH | 2 | ALCAN | F | 33 | 4 | 4 |   |   | 0 |
| BIM-26-004448 | 2026-04-11 16:20 | 2026-04-13 07:25 | fsoto | 1011 | MRM-1 | ACH | 1 | PS | T | 24380 |   | 14760 |   |   | 0 |
| BIM-26-004449 | 2026-04-13 11:02 | 2026-04-13 11:10 | sstephens | 1058 |   | CASH | 1 | ALCAN | F | 178 | 7 | 7 | PCT | 5 | 8 |
| BIM-26-004449 | 2026-04-13 11:02 | 2026-04-13 11:10 | sstephens | 1058 |   | CASH | 2 | SS304 | F | 91 | 6 | 6 |   |   | 0 |
| BIM-26-004450 | 2026-04-13 14:48 | 2026-04-13 15:03 | sstephens | 1023 |   | CHECK | 1 | CU2 | F | 341 | 11 | 11 | PCT | 1.5 | 4 |
| BIM-26-004450 | 2026-04-13 14:48 | 2026-04-13 15:03 | sstephens | 1023 |   | CHECK | 2 | CU1 | F | 94 | 11 | 11 |   |   | 0 |
| BIM-26-004450 | 2026-04-13 14:48 | 2026-04-13 15:03 | sstephens | 1023 |   | CHECK | 3 | BRS | F | 127 | 11 | 11 |   |   | 0 |
| BIM-26-004451 | 2026-04-14 09:33 | 2026-04-14 09:54 | sstephens | 1017 | SAP-1 | CASH | 1 | SHRED | T | 18480 |   | 12340 | PCT | 4.5 | 276 |
| BIM-26-004452 | 2026-04-14 13:16 | 2026-04-14 13:42 | fsoto | 1004 | OVW-1 | CHECK | 1 | HMS2 | T | 66820 |   | 31480 | PCT | 2 | 706 |
| BIM-26-004453 | 2026-04-15 10:09 | 2026-04-15 10:17 | fsoto | 1061 |   | CASH | 1 | BRS | F | 41 | 2 | 2 |   |   | 0 |
| BIM-26-004454 | 2026-04-15 15:27 | 2026-04-15 15:55 | sstephens | 1070 | NDL-1 | CHECK | 1 | HMS1 | T | 59940 |   | 32640 | PCT | 2.5 | 682 |
| BIM-26-004454 | 2026-04-15 15:27 | 2026-04-15 15:55 | sstephens | 1070 | NDL-1 | CHECK | 2 | RAIL | T | 40180 | 32640 | 32640 |   |   | 0 |
| BIM-26-004455 | 2026-04-16 08:50 | 2026-04-16 09:12 | sstephens | 1036 | WES-3 | ACH | 1 | ALEXT | F | 733 | 52 | 52 |   |   | 0 |

… (7 more rows and more columns in the original file)

## posting.py

[Open the file](inputs/posting.py) · Python code, 14 KB

```
"""
YardTicket - ticket posting engine
Tarewright Software LLC, Pittsburgh PA

Everything that changes a ticket, the inventory or the cash drawer goes
through the four public functions here. The scale screen, the pay window
and the import job all call this module; none of them write to the tables
themselves.

    open_ticket   start a ticket for a customer
    add_line      weigh one commodity onto an open ticket
    post_ticket   price it, pay it, receive the material
    void_ticket   undo a posted ticket

Rules: YardTicket Posting Rules 3.4. Refusals are raised as TicketError
with a short code in .code.

Connections must come from connect() so that rows can be read by name and
foreign keys are on.
"""

import sqlite3
from datetime import date
from decimal import Decimal, ROUND_HALF_UP

__version__ = "3.4.0-rc2"

LB_PER_UNIT = {"LB": 1, "CWT": 100, "NT": 2000, "GT": 2240}
PAY_METHODS = ("CASH", "CHECK", "ACH")

# scale code: (division in lb, capacity in lb)
SCALES = {"T": (20, 160000), "F": (1, 5000)}


class TicketError(Exception):
    """A rule refused the request. .code is stable, the text is not."""

    def __init__(self, code, message):
        super().__init__("%s: %s" % (code, message))
        self.code = code


def connect(path=":memory:"):
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


# ---------------------------------------------------------------- helpers

def _setting(conn, name):
    row = conn.execute("SELECT value FROM settings WHERE name = ?", (name,)).fetchone()
    if row is None:
        raise KeyError("setting %s is missing" % name)
    return row["value"]


def _day(stamp):
    """Calendar day of a 'YYYY-MM-DD HH:MM' stamp."""
    return date.fromisoformat(stamp[:10])


def _ticket(conn, ticket_id):
    row = conn.execute("SELECT * FROM tickets WHERE ticket_id = ?", (ticket_id,)).fetchone()
    if row is None:
        raise TicketError("E-TICKET", "no ticket with id %r" % (ticket_id,))
    return row


def _lines(conn, ticket_id):
    return conn.execute(
        "SELECT l.*, c.unit, c.restricted FROM ticket_lines l"
        " JOIN commodities c ON c.code = l.commodity"
        " WHERE l.ticket_id = ? ORDER BY l.line_no",
        (ticket_id,),
    ).fetchall()


def _whole(value):
    return isinstance(value, int) and not isinstance(value, bool)


def _check_weight(scale, gross_lb, tare_lb):
    division, capacity = SCALES[scale]
    for label, value in (("gross", gross_lb), ("tare", tare_lb)):
        if not _whole(value) or value < 0:
            raise TicketError("E-WEIGHT", "%s must be a whole number of pounds" % label)
        if value % division:
            raise TicketError("E-WEIGHT", "%s is not a multiple of %d lb" % (label, division))
    if gross_lb > capacity:
        raise TicketError("E-WEIGHT", "gross is over the scale capacity")
    if gross_lb <= tare_lb:
        raise TicketError("E-WEIGHT", "gross must be more than tare")


def _stored_tare(conn, ticket):
    """Tare on file for the ticket's truck, if it is recent enough."""
    if ticket["truck_id"] is None:
        raise TicketError("E-TARE", "no tare entered and no truck on the ticket")
    truck = conn.execute(
        "SELECT tare_lb, tared_on FROM trucks WHERE truck_id = ?", (ticket["truck_id"],)
    ).fetchone()
    age = (_day(ticket["opened_at"]) - date.fromisoformat(truck["tared_on"])).days
    # YT-409: day 90 itself is still good
    if age > int(_setting(conn, "stored_tare_days")):
        raise TicketError("E-TARE", "stored tare is %d days old" % age)
    return truck["tare_lb"]


def _deduction(base_lb, ded_type, ded_value):
    """Pounds to take off for dirt, moisture or attachments."""
    if ded_type is None:
        if ded_value is not None:
            raise TicketError("E-DEDUCT", "deduction value without a type")
        return 0
    if ded_type == "PCT":
        if not isinstance(ded_value, (int, float)) or not 0.5 <= ded_value <= 50:
            raise TicketError("E-DEDUCT", "percent must be 0.5 to 50")
        if ded_value * 2 != int(ded_value * 2):
            raise TicketError("E-DEDUCT", "percent goes in steps of 0.5")
        # YT-421: round to the nearest pound, was int()
        ded_lb = round(base_lb * ded_value / 100)
    elif ded_type == "LB":
        if not _whole(ded_value) or ded_value < 1:
            raise TicketError("E-DEDUCT", "pounds off must be a whole number, 1 or more")
        ded_lb = ded_value
    else:
        raise TicketError("E-DEDUCT", "unknown deduction type %r" % (ded_type,))
    if base_lb - ded_lb < 1:
        raise TicketError("E-DEDUCT", "deduction leaves no net weight")
    return ded_lb


def _price(conn, commodity, price_group, on_day):
    """Newest price on or before on_day; the customer's group first, then STD."""
    for group in (price_group, "STD"):
        row = conn.execute(
            "SELECT price_cents FROM prices"
            " WHERE commodity = ? AND price_group = ? AND effective <= ?"
            " ORDER BY effective DESC LIMIT 1",
            (commodity, group, on_day.isoformat()),
        ).fetchone()
        if row is not None:
            return row["price_cents"]
    raise TicketError("E-PRICE", "no price for %s on %s" % (commodity, on_day))


def _extend(net_lb, price_cents, unit):
    amount = Decimal(net_lb) * price_cents / LB_PER_UNIT[unit]
    return int(amount.quantize(Decimal(1), rounding=ROUND_HALF_UP))


def _round_cash(cents):
    """Nearest nickel. New in 3.4."""
    return (cents + 2) // 5 * 5


def _check_id(conn, ticket):
    cust = conn.execute(
        "SELECT id_number, id_expiry FROM customers WHERE customer_id = ?",
        (ticket["customer_id"],),
    ).fetchone()
    if not cust["id_number"] or not cust["id_expiry"]:
        raise TicketError("E-ID", "restricted material needs an ID on file")
    if date.fromisoformat(cust["id_expiry"]) < _day(ticket["opened_at"]):
        raise TicketError("E-ID", "ID on file expired %s" % cust["id_expiry"])


def _check_cash(conn, amount_cents, restricted):
    limit = int(_setting(conn, "cash_limit_cents"))
    if restricted:
        limit = min(limit, int(_setting(conn, "cash_limit_restricted_cents")))
    if amount_cents > limit:
        raise TicketError("E-CASHLIMIT", "over the cash limit, pay by check or ACH")
    # YT-427: look in the drawer before anything is written
    drawer = conn.execute("SELECT balance_cents FROM cash_drawer WHERE drawer_id = 1").fetchone()
    if amount_cents > drawer["balance_cents"]:
        raise TicketError("E-DRAWER", "not enough cash in the drawer")


def _move(conn, ticket_id, commodity, kind, lb, at):
    conn.execute(
        "INSERT INTO inventory_moves (ticket_id, commodity, kind, lb, moved_at)"
        " VALUES (?, ?, ?, ?, ?)",
        (ticket_id, commodity, kind, lb, at),
    )
    conn.execute(
        "UPDATE inventory SET on_hand_lb = on_hand_lb + ? WHERE commodity = ?", (lb, commodity)
    )


# ----------------------------------------------------------------- public

def open_ticket(conn, customer_id, opened_at, truck_id=None):
    """Start a ticket. Returns the new ticket_id."""
    cust = conn.execute(
        "SELECT on_hold FROM customers WHERE customer_id = ?", (customer_id,)
    ).fetchone()
    if cust is None:
        raise TicketError("E-CUSTOMER", "no customer %r" % (customer_id,))
    if cust["on_hold"]:
        raise TicketError("E-HOLD", "customer is on hold")
    if truck_id is not None:
        truck = conn.execute(
            "SELECT customer_id FROM trucks WHERE truck_id = ?", (truck_id,)
        ).fetchone()
        if truck is None or truck["customer_id"] != customer_id:
            raise TicketError("E-TRUCK", "truck %r is not on file for this customer" % (truck_id,))
    with conn:
        seq = int(_setting(conn, "next_ticket_seq"))
        ticket_no = "%s-%06d" % (_setting(conn, "ticket_prefix"), seq)
        cur = conn.execute(
            "INSERT INTO tickets (ticket_no, customer_id, truck_id, opened_at)"
            " VALUES (?, ?, ?, ?)",
            (ticket_no, customer_id, truck_id, opened_at),
        )
        conn.execute(
            "UPDATE settings SET value = ? WHERE name = 'next_ticket_seq'", (str(seq + 1),)
        )
    return cur.lastrowid


def add_line(conn, ticket_id, commodity, scale, gross_lb, tare_lb=None,
             ded_type=None, ded_value=None):
    """Weigh one commodity onto an open ticket. Returns the new line_id."""
    ticket = _ticket(conn, ticket_id)
    if ticket["status"] != "OPEN":
        raise TicketError("E-STATUS", "ticket is %s" % ticket["status"])
    item = conn.execute("SELECT active FROM commodities WHERE code = ?", (commodity,)).fetchone()
    if item is None or not item["active"]:
        raise TicketError("E-COMMODITY", "%r is not an active commodity" % (commodity,))
    if scale not in SCALES:
        raise TicketError("E-SCALE", "unknown scale %r" % (scale,))
    if tare_lb is None:
        if scale == "F":
            raise TicketError("E-TARE", "floor scale needs a tare, 0 is allowed")
        tare_lb = _stored_tare(conn, ticket)
    _check_weight(scale, gross_lb, tare_lb)
    base_lb = gross_lb - tare_lb
    ded_lb = _deduction(base_lb, ded_type, ded_value)
    with conn:
        line_no = conn.execute(
            "SELECT COALESCE(MAX(line_no), 0) + 1 FROM ticket_lines WHERE ticket_id = ?",
            (ticket_id,),
        ).fetchone()[0]
        cur = conn.execute(
            "INSERT INTO ticket_lines (ticket_id, line_no, commodity, scale, gross_lb, tare_lb,"
            " ded_type, ded_value, ded_lb, net_lb) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (ticket_id, line_no, commodity, scale, gross_lb, tare_lb,
             ded_type, ded_value, ded_lb, base_lb - ded_lb),
        )
    return cur.lastrowid


def post_ticket(conn, ticket_id, pay_method, user, posted_at):
    """Price, pay and receive an open ticket. Returns the payout in cents."""
    ticket = _ticket(conn, ticket_id)
    if ticket["status"] != "OPEN":
        raise TicketError("E-STATUS", "ticket is %s" % ticket["status"])
    if pay_method not in PAY_METHODS:
        raise TicketError("E-PAYMETHOD", "unknown pay method %r" % (pay_method,))
    lines = _lines(conn, ticket_id)
    if not lines:                                   # YT-415
        raise TicketError("E-EMPTY", "ticket has no lines")

    restricted = any(line["restricted"] for line in lines)      # YT-430: any line, not line 1
    if restricted:
        _check_id(conn, ticket)

    group = conn.execute(
        "SELECT price_group FROM customers WHERE customer_id = ?", (ticket["customer_id"],)
    ).fetchone()["price_group"]
    priced = []
    for line in lines:
        # YT-412: price as of the day the ticket was opened
        price = _price(conn, line["commodity"], group, _day(ticket["opened_at"]))
        priced.append((line, price, _extend(line["net_lb"], price, line["unit"])))
    total = sum(ext for _, _, ext in priced)

    payout = total
    if pay_method == "CASH":                        # YT-433: cash only
        payout = _round_cash(total)
        _check_cash(conn, payout, restricted)

    with conn:
        for line, price, ext in priced:
            conn.execute(
                "UPDATE ticket_lines SET price_cents = ?, ext_cents = ? WHERE line_id = ?",
                (price, ext, line["line_id"]),
            )
            _move(conn, ticket_id, line["commodity"], "RECEIPT", line["net_lb"], posted_at)
        conn.execute(
            "UPDATE tickets SET status = 'POSTED', posted_at = ?, posted_by = ?, pay_method = ?,"
            " total_cents = ?, rounding_cents = ?, payout_cents = ? WHERE ticket_id = ?",
            (posted_at, user, pay_method, total, payout - total, payout, ticket_id),
        )
        conn.execute(
            "INSERT INTO payments (ticket_id, method, amount_cents, paid_at) VALUES (?, ?, ?, ?)",
            (ticket_id, pay_method, payout, posted_at),
        )
        if pay_method == "CASH":
            conn.execute(
                "UPDATE cash_drawer SET balance_cents = balance_cents - ? WHERE drawer_id = 1",
                (payout,),
            )
        conn.execute(
            "INSERT INTO audit_log (ticket_id, action, username, logged_at, detail)"
            " VALUES (?, 'POST', ?, ?, ?)",
            (ticket_id, user, posted_at, "%s %d" % (pay_method, payout)),
        )
    return payout


def void_ticket(conn, ticket_id, user, reason, voided_at):
    """Undo a posted ticket on the day it was posted."""
    ticket = _ticket(conn, ticket_id)
    if ticket["status"] != "POSTED":                # YT-398
        raise TicketError("E-STATUS", "ticket is %s" % ticket["status"])
    if not reason or not reason.strip():            # YT-404
        raise TicketError("E-REASON", "a void needs a reason")
    if _day(voided_at) != _day(ticket["posted_at"]):
        raise TicketError("E-VOIDDAY", "tickets can only be voided on the day they were posted")

    received = {line["commodity"]: line["net_lb"] for line in _lines(conn, ticket_id)}
    with conn:
        for commodity, net_lb in received.items():
            _move(conn, ticket_id, commodity, "VOID", -net_lb, voided_at)
        conn.execute("UPDATE payments SET status = 'VOID' WHERE ticket_id = ?", (ticket_id,))
        if ticket["pay_method"] == "CASH":
            conn.execute(
                "UPDATE cash_drawer SET balance_cents = balance_cents + ? WHERE drawer_id = 1",
                (ticket["total_cents"],),
            )
        conn.execute(
            "UPDATE tickets SET status = 'VOID', voided_at = ?, voided_by = ?, void_reason = ?"
            " WHERE ticket_id = ?",
            (voided_at, user, reason.strip(), ticket_id),
        )
        conn.execute(
            "INSERT INTO audit_log (ticket_id, action, username, logged_at, detail)"
            " VALUES (?, 'VOID', ?, ?, ?)",
            (ticket_id, user, voided_at, reason.strip()),
        )
```

## release\_notes\_3.4.0-rc2.txt

[Open the file](inputs/release_notes_3.4.0-rc2.txt) · text, 2 KB

```
YardTicket 3.4.0-rc2
Posting engine notes                              T. Wallace, 13 May 2026
=========================================================================

This folder:  posting.py, schema.sql
Runs on:      Python 3.11 or newer, standard library only

NEW IN 3.4
  - Cash payouts are rounded to the nearest nickel (rule R-15).
    tickets.rounding_cents and tickets.payout_cents are new columns.
    total_cents is still the exact total.

rc2  (13 May)
  YT-398   void_ticket rewritten, second void is refused
  YT-433   nickel rounding applies to cash only
  YT-434   receipt shows the rounding line (printing, not in this folder)

rc1  (6 May)
  YT-401   plate on reprints (printing, not in this folder)
  YT-404   blank void reasons refused
  YT-409   stored tare good through day 90
  YT-412   price taken from the day the ticket was opened
  YT-415   empty tickets refused
  YT-421   percent deductions rounded, not cut off
  YT-427   drawer checked before anything is written
  YT-430   restricted limit looks at every line

NOT IN 3.4
  YT-417   camera
  YT-436   station name in the audit log, moved to 3.5

CALLING IT
  conn = posting.connect()            in memory, or pass a file path
  conn.executescript(...)             schema.sql, then yard data
  tid  = posting.open_ticket(conn, customer_id, opened_at, truck_id=None)
  posting.add_line(conn, tid, commodity, scale, gross_lb, tare_lb=None,
                   ded_type=None, ded_value=None)
  cents = posting.post_ticket(conn, tid, pay_method, user, posted_at)
  posting.void_ticket(conn, tid, user, reason, voided_at)

  Times are text, 'YYYY-MM-DD HH:MM'. Each function commits its own work.
  Existing 3.3 databases are upgraded by the installer; that script is
  released separately.
```

## schema.sql

[Open the file](inputs/schema.sql) · SQL code, 4 KB

```
-- YardTicket schema, 3.4.0-rc2
-- SQLite. Money is whole cents, weight is whole pounds, dates are ISO text.

PRAGMA foreign_keys = ON;

CREATE TABLE settings (
    name   TEXT PRIMARY KEY,
    value  TEXT NOT NULL
);

CREATE TABLE customers (
    customer_id  INTEGER PRIMARY KEY,
    name         TEXT    NOT NULL,
    price_group  TEXT    NOT NULL DEFAULT 'STD',
    id_number    TEXT,
    id_expiry    TEXT,
    on_hold      INTEGER NOT NULL DEFAULT 0 CHECK (on_hold IN (0, 1))
);

CREATE TABLE trucks (
    truck_id     TEXT    PRIMARY KEY,
    customer_id  INTEGER NOT NULL REFERENCES customers (customer_id),
    plate        TEXT    NOT NULL,
    tare_lb      INTEGER NOT NULL CHECK (tare_lb > 0),
    tared_on     TEXT    NOT NULL
);

CREATE TABLE commodities (
    code         TEXT    PRIMARY KEY,
    description  TEXT    NOT NULL,
    unit         TEXT    NOT NULL CHECK (unit IN ('LB', 'CWT', 'NT', 'GT')),
    restricted   INTEGER NOT NULL DEFAULT 0 CHECK (restricted IN (0, 1)),
    active       INTEGER NOT NULL DEFAULT 1 CHECK (active IN (0, 1))
);

CREATE TABLE prices (
    commodity    TEXT    NOT NULL REFERENCES commodities (code),
    price_group  TEXT    NOT NULL,
    effective    TEXT    NOT NULL,
    price_cents  INTEGER NOT NULL CHECK (price_cents > 0),
    PRIMARY KEY (commodity, price_group, effective)
);

CREATE TABLE tickets (
    ticket_id       INTEGER PRIMARY KEY,
    ticket_no       TEXT    NOT NULL UNIQUE,
    customer_id     INTEGER NOT NULL REFERENCES customers (customer_id),
    truck_id        TEXT    REFERENCES trucks (truck_id),
    status          TEXT    NOT NULL DEFAULT 'OPEN'
                            CHECK (status IN ('OPEN', 'POSTED', 'VOID')),
    opened_at       TEXT    NOT NULL,
    posted_at       TEXT,
    posted_by       TEXT,
    pay_method      TEXT    CHECK (pay_method IN ('CASH', 'CHECK', 'ACH')),
    total_cents     INTEGER,
    rounding_cents  INTEGER,            -- new in 3.4
    payout_cents    INTEGER,            -- new in 3.4
    voided_at       TEXT,
    voided_by       TEXT,
    void_reason     TEXT
);

CREATE TABLE ticket_lines (
    line_id      INTEGER PRIMARY KEY,
    ticket_id    INTEGER NOT NULL REFERENCES tickets (ticket_id),
    line_no      INTEGER NOT NULL,
    commodity    TEXT    NOT NULL REFERENCES commodities (code),
    scale        TEXT    NOT NULL CHECK (scale IN ('T', 'F')),
    gross_lb     INTEGER NOT NULL,
    tare_lb      INTEGER NOT NULL,
    ded_type     TEXT    CHECK (ded_type IN ('PCT', 'LB')),
    ded_value    REAL,
    ded_lb       INTEGER NOT NULL DEFAULT 0,
    net_lb       INTEGER NOT NULL,
    price_cents  INTEGER,
    ext_cents    INTEGER,
    UNIQUE (ticket_id, line_no)
);

CREATE TABLE inventory (
    commodity   TEXT    PRIMARY KEY REFERENCES commodities (code),
    opening_lb  INTEGER NOT NULL DEFAULT 0,
    on_hand_lb  INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE inventory_moves (
    move_id    INTEGER PRIMARY KEY,
    ticket_id  INTEGER NOT NULL REFERENCES tickets (ticket_id),
    commodity  TEXT    NOT NULL REFERENCES commodities (code),
    kind       TEXT    NOT NULL CHECK (kind IN ('RECEIPT', 'VOID')),
    lb         INTEGER NOT NULL,
    moved_at   TEXT    NOT NULL
);

CREATE TABLE payments (
    payment_id    INTEGER PRIMARY KEY,
    ticket_id     INTEGER NOT NULL REFERENCES tickets (ticket_id),
    method        TEXT    NOT NULL CHECK (method IN ('CASH', 'CHECK', 'ACH')),
    amount_cents  INTEGER NOT NULL,
    status        TEXT    NOT NULL DEFAULT 'PAID' CHECK (status IN ('PAID', 'VOID')),
    paid_at       TEXT    NOT NULL
);

CREATE TABLE cash_drawer (
    drawer_id      INTEGER PRIMARY KEY CHECK (drawer_id = 1),
    opening_cents  INTEGER NOT NULL,
    balance_cents  INTEGER NOT NULL
);

CREATE TABLE audit_log (
    audit_id   INTEGER PRIMARY KEY,
    ticket_id  INTEGER NOT NULL REFERENCES tickets (ticket_id),
    action     TEXT    NOT NULL CHECK (action IN ('POST', 'VOID')),
    username   TEXT    NOT NULL,
    logged_at  TEXT    NOT NULL,
    detail     TEXT
);
```

## seed\_yard.sql

[Open the file](inputs/seed_yard.sql) · SQL code, 6 KB

```
-- Test yard for the posting engine. Load after schema.sql.
-- Copied 2026-05-12 from the Brunot Iron & Metal (McKees Rocks) reference data,
-- price list through 1 June 2026. Plates and ID numbers are made up.
-- No tickets in here; drawer and inventory are at their opening figures.

INSERT INTO settings (name, value) VALUES
    ('ticket_prefix', 'BIM-26'),
    ('next_ticket_seq', '1'),
    ('stored_tare_days', '90'),
    ('cash_limit_cents', '100000'),
    ('cash_limit_restricted_cents', '10000');

INSERT INTO customers (customer_id, name, price_group, id_number, id_expiry, on_hold) VALUES
    (1004, 'Ohio Valley Wrecking Co.', 'DLR', 'PA-BL 118834', '2027-01-31', 0),
    (1011, 'McKees Rocks Machine & Tool', 'IND', 'PA 24 518 077', '2028-06-30', 0),
    (1017, 'Sheraden Auto Parts', 'STD', 'PA 19 440 216', '2026-11-12', 0),
    (1023, 'Chartiers Creek Plumbing & Heating', 'STD', 'PA 27 903 145', '2027-08-19', 0),
    (1030, 'Esplen Roofing Co.', 'STD', 'PA 22 675 390', '2026-04-30', 0),
    (1036, 'West End Electric Supply', 'IND', 'PA 25 136 882', '2029-02-14', 0),
    (1042, 'Corliss Street Salvage', 'DLR', 'PA 18 207 559', '2026-09-03', 1),
    (1055, 'Billy Powell', 'STD', 'PA 26 841 730', '2027-03-22', 0),
    (1058, 'Leticia Cole', 'STD', 'PA 28 319 604', '2028-12-05', 0),
    (1061, 'Angela Padilla', 'STD', NULL, NULL, 0),
    (1066, 'Stowe Township Public Works', 'IND', NULL, NULL, 0),
    (1070, 'Neville Demolition LLC', 'DLR', 'PA 23 054 918', '2026-05-14', 0);

INSERT INTO trucks (truck_id, customer_id, plate, tare_lb, tared_on) VALUES
    ('OVW-1', 1004, 'ZKT-4471', 31480, '2026-02-17'),
    ('OVW-2', 1004, 'ZKT-4502', 28960, '2026-03-05'),
    ('OVW-7', 1004, 'ZNB-1138', 33220, '2025-12-29'),
    ('MRM-1', 1011, 'YTD-8820', 14760, '2026-02-09'),
    ('SAP-1', 1017, 'ZHC-2093', 12340, '2026-03-11'),
    ('ERC-1', 1030, 'ZGL-6617', 10880, '2026-02-24'),
    ('WES-3', 1036, 'YWR-5508', 9740, '2026-03-18'),
    ('STP-12', 1066, 'MG-7714K', 21160, '2026-01-26'),
    ('NDL-1', 1070, 'ZPA-3385', 32640, '2026-03-20'),
    ('NDL-2', 1070, 'ZPA-3386', 30900, '2026-04-02');

INSERT INTO commodities (code, description, unit, restricted, active) VALUES
    ('SHRED', 'Shredder feed, mixed', 'GT', 0, 1),
    ('HMS1', 'No. 1 heavy melt', 'GT', 0, 1),
    ('HMS2', 'No. 2 heavy melt', 'GT', 0, 1),
    ('PS', 'Plate and structural, 5 ft', 'GT', 0, 1),
    ('RAIL', 'Railroad rail and track', 'GT', 1, 1),
    ('CAST', 'Cast iron, unprepared', 'NT', 0, 1),
    ('ALCAN', 'Aluminum cans, loose', 'LB', 0, 1),
    ('ALEXT', 'Aluminum extrusion 6063', 'LB', 0, 1),
    ('SS304', 'Stainless 304 solids', 'LB', 0, 1),
    ('BRS', 'Yellow brass, mixed', 'LB', 0, 1),
    ('CU1', 'Copper No. 1 bare bright', 'LB', 1, 1),
    ('CU2', 'Copper No. 2', 'LB', 1, 1),
    ('INSWR', 'Insulated copper wire, THHN', 'CWT', 1, 1),
    ('LEADBT', 'Lead-acid batteries', 'LB', 0, 1),
    ('CATCON', 'Catalytic converters, detached', 'LB', 1, 1),
    ('LTIRON', 'Light iron (use SHRED)', 'GT', 0, 0);

-- group STD is the posted board price
INSERT INTO prices (commodity, price_group, effective, price_cents) VALUES
    ('SHRED', 'STD', '2026-03-02', 19500),
    ('SHRED', 'STD', '2026-04-01', 20200),
    ('SHRED', 'STD', '2026-05-01', 19800),
    ('SHRED', 'IND', '2026-03-02', 21500),
    ('SHRED', 'IND', '2026-04-01', 22300),
    ('SHRED', 'IND', '2026-05-01', 21900),
    ('SHRED', 'DLR', '2026-03-02', 22500),
    ('SHRED', 'DLR', '2026-04-01', 23250),
    ('HMS1', 'STD', '2026-03-02', 27500),
    ('HMS1', 'STD', '2026-04-01', 28400),
    ('HMS1', 'STD', '2026-05-01', 27900),
    ('HMS1', 'IND', '2026-03-02', 29000),
    ('HMS1', 'IND', '2026-04-01', 29950),
    ('HMS1', 'DLR', '2026-03-02', 29800),
    ('HMS1', 'DLR', '2026-04-01', 30750),
    ('HMS1', 'DLR', '2026-05-01', 30200),
    ('HMS2', 'STD', '2026-03-02', 25600),
    ('HMS2', 'STD', '2026-04-01', 26350),
    ('HMS2', 'STD', '2026-05-01', 25900),
    ('HMS2', 'DLR', '2026-03-02', 27750),
    ('HMS2', 'DLR', '2026-04-01', 28600),
    ('PS', 'STD', '2026-03-02', 29500),
    ('PS', 'STD', '2026-04-01', 30400),
    ('PS', 'IND', '2026-03-02', 31200),
    ('PS', 'IND', '2026-04-01', 32150),
    ('PS', 'IND', '2026-05-01', 31600),
    ('RAIL', 'STD', '2026-03-02', 30500),
    ('RAIL', 'STD', '2026-04-01', 31250),
    ('RAIL', 'STD', '2026-06-01', 32000),
    ('CAST', 'STD', '2026-03-02', 21000),
    ('CAST', 'STD', '2026-04-13', 21650),
    ('ALCAN', 'STD', '2026-03-02', 58),
    ('ALCAN', 'STD', '2026-04-13', 61),
    ('ALCAN', 'STD', '2026-06-01', 64),
    ('ALEXT', 'STD', '2026-03-02', 92),
    ('ALEXT', 'STD', '2026-04-13', 96),
    ('ALEXT', 'IND', '2026-03-02', 101),
    ('SS304', 'STD', '2026-03-02', 52),
    ('SS304', 'STD', '2026-04-01', 54),
    ('SS304', 'DLR', '2026-03-02', 59),
    ('BRS', 'STD', '2026-03-02', 285),
    ('BRS', 'STD', '2026-04-13', 292),
    ('CU1', 'STD', '2026-03-02', 455),
    ('CU1', 'STD', '2026-04-01', 462),
    ('CU1', 'STD', '2026-04-13', 471),
    ('CU1', 'DLR', '2026-03-02', 478),
    ('CU1', 'DLR', '2026-04-01', 486),
    ('CU2', 'STD', '2026-03-02', 415),
    ('CU2', 'STD', '2026-04-01', 421),
    ('CU2', 'STD', '2026-04-13', 430),
    ('INSWR', 'STD', '2026-03-02', 16550),
    ('INSWR', 'STD', '2026-04-01', 16825),
    ('INSWR', 'STD', '2026-04-13', 17175),
    ('INSWR', 'DLR', '2026-03-02', 17350),
    ('LEADBT', 'STD', '2026-03-02', 21),
    ('LEADBT', 'STD', '2026-04-01', 22),
    ('LTIRON', 'STD', '2026-03-02', 17000);

INSERT INTO inventory (commodity, opening_lb, on_hand_lb) VALUES
    ('SHRED', 412300, 412300),
    ('HMS1', 286140, 286140),
    ('HMS2', 198760, 198760),
    ('PS', 143520, 143520),
    ('RAIL', 61880, 61880),
    ('CAST', 54400, 54400),
    ('ALCAN', 8215, 8215),
    ('ALEXT', 12470, 12470),
    ('SS304', 9930, 9930),
    ('BRS', 4385, 4385),
    ('CU1', 3120, 3120),
    ('CU2', 5264, 5264),
    ('INSWR', 6748, 6748),
    ('LEADBT', 15960, 15960),
    ('CATCON', 0, 0),
    ('LTIRON', 0, 0);

INSERT INTO cash_drawer (drawer_id, opening_cents, balance_cents) VALUES
    (1, 750000, 750000);
```

## tracker\_export\_2026-05-13.csv

[Open the file](inputs/tracker_export_2026-05-13.csv) · CSV table, 4 KB

| ID | Title | Component | Severity | Status | Found in | Fixed in | Reported by | Reported on | Assigned to | Steps | Expected | Actual | Resolution note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| YT-398 | Voiding the same ticket twice takes the weight off twice | Posting | High | Fixed | 3.3.1 | 3.4.0-rc2 | Bruce Friedman | 2026-03-19 | Timothy Wallace | Post a ticket for SHRED, 10,000 lb net. Void it. Click Void again before the screen refreshes. | Second void refused, on hand back to where it started | Second void goes through, on hand is 10,000 lb too low | void\_ticket rewritten. Second void is E-STATUS. |
| YT-401 | Reprinted ticket drops the truck plate | Printing | Low | Fixed | 3.3.1 | 3.4.0-rc1 | Bruce Friedman | 2026-03-24 | Timothy Wallace | Reprint any ticket with a truck on it | Plate prints under the customer name | Plate line is blank | Reprint template now uses the same query as the original. |
| YT-404 | Void accepts a reason of spaces | Posting | Medium | Fixed | 3.3.1 | 3.4.0-rc1 | Sara Mensah | 2026-03-27 | Timothy Wallace | Post a ticket, void it with three spaces in the reason box | Refused | Voided, reason column is blank | Reason is stripped before the check. |
| YT-409 | Stored tare refused on day 90 | Posting | Medium | Fixed | 3.3.2 | 3.4.0-rc1 | Bruce Friedman | 2026-04-06 | Timothy Wallace | Truck tared 6 January, ticket opened 6 April, no tare entered | Stored tare used, 90 days is allowed | E-TARE | Comparison corrected. |
| YT-412 | Overnight ticket paid at the next day's price | Posting | High | Fixed | 3.3.2 | 3.4.0-rc1 | Bruce Friedman | 2026-04-07 | Timothy Wallace | Open a ticket on the last day of a price list, post it the next morning after the new prices take effect | Price from the day it was opened | Price from the day it was posted. Brunot had one of these over 31 March to 1 April. | Price lookup takes the opening day now. |
| YT-415 | Empty ticket can be posted for \$0.00 | Posting | Medium | Fixed | 3.3.2 | 3.4.0-rc1 | Sara Mensah | 2026-04-09 | Timothy Wallace | Open a ticket, add no lines, post it | E-EMPTY | Posts with a \$0.00 payment row | Check added. |
| YT-417 | Camera still shows previous truck | Camera | Low | Open | 3.3.2 |   | Judy Thomas | 2026-04-14 | Timothy Wallace | Weigh two trucks within a minute of each other | Picture of the second truck | Picture of the first truck | Waiting on the camera vendor. |
| YT-421 | Percent deduction always rounds down | Posting | High | Fixed | 3.3.2 | 3.4.0-rc1 | Bruce Friedman | 2026-04-17 | Timothy Wallace | Truck scale line, 1,300 lb after tare, deduct 3.5 percent (45.5 lb) | 46 lb off, 1,254 net | 45 lb off, 1,255 net | Was cutting off the fraction. Rounds now. |
| YT-427 | Posting refused for an empty drawer still moves inventory | Posting | High | Fixed | 3.3.2 | 3.4.0-rc1 | Sara Mensah | 2026-04-23 | Timothy Wallace | Set the drawer to \$20.00. Post a cash ticket for \$50.00. | E-DRAWER, nothing written | E-DRAWER, but on hand went up and a move was written | Drawer is checked before the first write. |
| YT-430 | Restricted cash limit missed when copper is not the first line | Posting | High | Fixed | 3.3.2 | 3.4.0-rc1 | Judy Thomas | 2026-04-28 | Timothy Wallace | Cash ticket, line 1 ALCAN 50 lb, line 2 CU2 40 lb | E-CASHLIMIT, total is over \$100.00 | Posts and pays cash | Looks at every line. |
| YT-433 | Check payouts rounded to the nickel | Posting | High | Fixed | 3.4.0-rc1 | 3.4.0-rc2 | Sara Mensah | 2026-05-08 | Timothy Wallace | Post a ticket totalling \$41.28 by check | Check for \$41.28, rounding 0 | Check for \$41.30 | Rounding is for cash only. |
| YT-434 | Nickel rounding line missing on printed receipt | Printing | Medium | Fixed | 3.4.0-rc1 | 3.4.0-rc2 | Sara Mensah | 2026-05-08 | Timothy Wallace | Print the receipt of a cash ticket that rounds | Total, rounding and payout on three lines | Payout only | Added to the receipt template. |
| YT-436 | Audit log does not record which PC the user was on | Posting | Low | Deferred | 3.4.0-rc1 |   | Bruce Friedman | 2026-05-11 | Timothy Wallace | Post a ticket, look at the audit row | Station name in the row | No station name | Needs a schema change. Moved to 3.5. |
