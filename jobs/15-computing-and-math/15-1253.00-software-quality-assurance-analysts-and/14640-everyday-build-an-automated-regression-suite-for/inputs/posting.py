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
