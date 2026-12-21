"""KRS Monitor - dispatcher.

Takes alarm events from the engine and works through the site's policy:
who to call, in what order, until somebody has the alarm.
"""
import logging
from datetime import timedelta

from alarm_engine import DAYS, in_window

log = logging.getLogger("dispatcher")

RETRY_WAITS_S = (15, 60, 240, 840)


class ProviderError(Exception):
    """Non-2xx from the voice/SMS provider's API."""


class Dispatcher:
    VERSION = "5.8.1"

    def __init__(self, config, voice, mailbox, clock):
        self.config = config
        self.voice = voice
        self.mailbox = mailbox
        self.clock = clock      # site local time
        self.sent = {}          # alarm key -> when it was sent
        log.info("dispatcher %s started, site time America/Los_Angeles", self.VERSION)

    # ---- events from the engine --------------------------------------------

    def handle(self, event):
        if event["kind"] == "CLEAR":
            self._clear(event)
        else:
            self._raise(event)

    @staticmethod
    def _key(event):
        return f"{event['unit']}:{event['kind']}"

    def _clear(self, event):
        self.sent.pop(self._key(event), None)
        log.info("%s %s cleared", event["unit"], event["was"])

    def _raise(self, event):
        now = self.clock.now()
        key = self._key(event)
        label = f"{event['unit']} {event['kind']}"

        # The engine re-publishes open alarms after a restart. Don't page twice.
        earlier = self.sent.get(key)
        if earlier and now - earlier < timedelta(hours=self.config.dispatch["dedupe_hours"]):
            log.info("%s already sent %s, skipping", label, earlier.strftime("%m-%d %H:%M"))
            return
        self.sent[key] = now

        policy = self.config.policy_for(event["unit"])
        log.info("%s policy=%s", label, policy)
        for target in self.config.policies[policy]:
            contact = self.on_call(self.clock.now()) if target == "oncall" else target
            if contact == "mailbox":
                self.mailbox.post(event)
                log.info("%s notice filed to site mailbox", label)
                return

            result = self._call(contact, event)
            if result["status"] == "completed":
                log.info("%s acknowledged by %s", label, contact)
                return
            log.info("%s %s: %s, trying next contact", label, contact, result["status"])
            self.clock.sleep(self.config.dispatch["ack_wait_min"] * 60)

        log.error("%s policy %s exhausted, nobody reached", label, policy)

    # ---- people ------------------------------------------------------------

    def on_call(self, now):
        minute = now.hour * 60 + now.minute
        for days, start, end, contact in self.config.shifts:
            if DAYS[now.weekday()] in days and in_window(minute, start, end):
                return contact
        log.warning("no shift matches %s, using mailbox", now)
        return "mailbox"

    def _call(self, contact, event):
        """Place the call and wait for it to finish.

        The provider hands back its call record: sid, status, duration,
        answered_by, digits.
        """
        number = self.config.contacts[contact]["phone"]
        result = self._with_retry(lambda: self.voice.call(number, event))
        log.info("call %s to %s (%s): %s, %ss", result["sid"], contact, number,
                 result["status"], result["duration"])
        return result

    def _with_retry(self, send):
        for wait in RETRY_WAITS_S + (None,):
            try:
                return send()
            except ProviderError as exc:
                if wait is None:
                    log.error("provider: %s, giving up", exc)
                    return {"sid": "-", "status": "failed", "duration": 0}
                log.error("provider: %s, retry in %ss", exc, wait)
                self.clock.sleep(wait)

    # ---- scheduled ---------------------------------------------------------

    def weekly_test(self):
        """Mondays 10:00. Plays the test message to the lab desk."""
        result = self._call("lab_desk", {"unit": "TEST", "kind": "TEST"})
        log.info("weekly test call %s", "ok" if result["status"] == "completed" else "FAILED")

    def nightly_digest(self, open_alarms, gateways_up, gateways):
        """Every night 22:00, by text to the site manager."""
        body = f"{self.config.site}: {open_alarms} open alarms, {gateways_up}/{gateways} gateways online"
        number = self.config.contacts["manager"]["phone"]
        result = self._with_retry(lambda: self.voice.sms(number, body))
        log.info("digest %s to manager: %s \"%s\"", result["sid"], result["status"], body)
