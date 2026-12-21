"""
Balance drivers for BatchWeigh.

A driver has readings(stream), which yields one Reading per message from the balance, or
None for a message that can't be used (overload, garbage on the line). stream is an open
serial port or a capture file opened in binary; either way an empty read means the balance
has stopped sending and the driver should return.

Reading.grams is always grams, whatever the balance is set to display.
"""

import collections
import re

Reading = collections.namedtuple("Reading", "grams stable net")


class ScaleError(Exception):
    pass


class PL4100(object):
    """Ostrander PL-4100, continuous output, 2400 7E1.

        ST,NT,+ 1234.56  g<CR><LF>

    ST stable / US in motion / OL overload, NT net / GS gross. Grams only.
    """

    LINE = re.compile(r"^(ST|US|OL),(NT|GS),([+-])\s*(\d+\.\d+)\s+g$")

    def readings(self, stream):
        while True:
            raw = stream.readline()
            if not raw:
                return
            yield self.parse(raw)

    def parse(self, raw):
        m = self.LINE.match(raw.decode("ascii", "replace").strip())
        if not m or m.group(1) == "OL":
            return None
        grams = float(m.group(4))
        if m.group(3) == "-":
            grams = -grams
        return Reading(grams, m.group(1) == "ST", m.group(2) == "NT")


# stations.balance -> driver
DRIVERS = {
    "PL4100": PL4100,
}


def get_driver(code):
    try:
        return DRIVERS[code]()
    except KeyError:
        raise ScaleError("no driver for balance %r" % code)
