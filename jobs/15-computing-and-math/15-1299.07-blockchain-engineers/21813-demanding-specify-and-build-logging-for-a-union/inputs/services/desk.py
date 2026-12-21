"""Credential desk. Checks a member against the roll and signs one blinded ballot token.

The browser blinds the token before it gets here and unblinds it afterwards, so the
desk never sees the token the relay will see.
"""
import logging

log = logging.getLogger("desk")

MAX_PIN_FAILS = 5


class Desk:
    def __init__(self, cfg, clock, roll, blind_key):
        self.cfg = cfg
        self.clock = clock
        self.roll = roll                    # member number -> PIN
        self.n, self.d = blind_key
        self.issued = set()                 # roll.db: member number, issued yes/no
        self.fails = {}
        self.locked = set()
        log.info("desk starting")
        log.debug("config %s", cfg)

    # ---- members -------------------------------------------------------------

    def signin(self, req):
        """req: member, pin, blinded, sid, ip, ua   ->  (status, body)"""
        member = req["member"]
        log.debug("REQ signin ip=%s sid=%s ua=%r", req["ip"], req["sid"], req["ua"])
        now = self.clock.now()

        if not (self.cfg["POLLS_OPEN"] <= now < self.cfg["POLLS_CLOSE"]):
            return 403, {"error": "polls are closed"}

        if member not in self.roll:
            log.warning("NO SUCH MEMBER member=%s ip=%s", member, req["ip"])
            return 404, {"error": "not on the roll"}

        if member in self.locked:
            return 423, {"error": "locked, call support"}

        if self.roll[member] != req["pin"]:
            self.fails[member] = self.fails.get(member, 0) + 1
            log.warning("PIN BAD member=%s pin=%s sid=%s", member, req["pin"], req["sid"])
            if self.fails[member] >= MAX_PIN_FAILS:
                self.locked.add(member)
            return 401, {"error": "wrong PIN"}

        if member in self.issued:
            log.info("ALREADY ISSUED member=%s sid=%s", member, req["sid"])
            return 409, {"error": "credential already issued"}

        sig = pow(int(req["blinded"], 16), self.d, self.n)
        self.issued.add(member)
        self.fails.pop(member, None)
        log.info("ISSUED member=%s sid=%s", member, req["sid"])
        return 200, {"signed": "%x" % sig}

    # ---- staff ---------------------------------------------------------------

    def admin(self, req):
        """req: action, key, operator, and member or pin where the action needs them"""
        log.info("ADMIN %s key=%s", req["action"], req["key"])
        if req["key"] != self.cfg["DESK_ADMIN_KEY"]:
            return 403, {"error": "bad key"}
        if req["action"] == "unlock":
            self.locked.discard(req["member"])
            self.fails.pop(req["member"], None)
        elif req["action"] == "reset_pin":
            self.roll[req["member"]] = req["pin"]
            self.locked.discard(req["member"])
            self.fails.pop(req["member"], None)
        elif req["action"] == "roll_count":
            return 200, {"roll": len(self.roll), "issued": len(self.issued)}
        else:
            return 400, {"error": "unknown action"}
        return 200, {"ok": True}
