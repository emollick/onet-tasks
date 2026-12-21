"""Shared bits for the desk and the relay: settings, clock, logging.   J. Vasquez, Feb 2026"""
import logging
import os
from datetime import datetime, timedelta, timezone

CDT = timezone(timedelta(hours=-5), "CDT")

# Defaults are the rehearsal values. On the host they come from docker-compose.yml.
DEFAULTS = {
    "ELECTION_ID": "L52-2026-REHEARSAL",
    "POLLS_OPEN": "2026-04-28T07:00:00-05:00",
    "POLLS_CLOSE": "2026-04-29T20:00:00-05:00",
    "GRACE_MIN": "15",            # credential already issued: may still cast this long after close
    "RPC_URL": "https://eth-sepolia.nodeprairie.io/v2/kP7wQz3nRt8sVb2YcLx5Hd9M",
    "CHAIN_ID": "11155111",
    "ANCHOR_CONTRACT": "0x7c41D09bE2f5A86c13eF0b94a7735dD2cE81B64a",
    "ANCHOR_SIGNER_KEY": "0x8d1f5a7be04c92e36f0ab1d7c5524e98f6aa03bd71c84e2f95b06d3ac7e1f42b",
    "DESK_ADMIN_KEY": "halsted-desk-7741",
    "MAX_BATCH": "25",
    "FLUSH_AFTER_S": "600",
    "REPRICE_AFTER_S": "300",
    "LOG_LEVEL": "DEBUG",
}


def load_config():
    cfg = {k: os.environ.get(k, v) for k, v in DEFAULTS.items()}
    for k in ("GRACE_MIN", "CHAIN_ID", "MAX_BATCH", "FLUSH_AFTER_S", "REPRICE_AFTER_S"):
        cfg[k] = int(cfg[k])
    for k in ("POLLS_OPEN", "POLLS_CLOSE"):
        cfg[k] = datetime.fromisoformat(cfg[k])
    return cfg


class Clock:
    """Wall clock in production. The replay sets .fixed and moves it along."""
    fixed = None

    def now(self):
        return self.fixed or datetime.now(CDT)


clock = Clock()


class _Formatter(logging.Formatter):
    def formatTime(self, record, datefmt=None):
        t = clock.now()
        return t.strftime("%Y-%m-%d %H:%M:%S.") + "%03d" % (t.microsecond // 1000)


def setup_logging(level, stream):
    """Everything goes to one stream; the container's stdout in production."""
    h = logging.StreamHandler(stream)
    h.setFormatter(_Formatter("%(asctime)s %(levelname)-5s %(name)s %(message)s"))
    root = logging.getLogger()
    root.handlers[:] = [h]
    root.setLevel(level)


class RpcError(Exception):
    """The node answered with a JSON-RPC error."""


class RpcTimeout(Exception):
    """The node did not answer in time."""
