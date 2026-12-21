"""Quick checks to run before a build goes out:  python check_batchweigh.py"""

import io
import os
import unittest

import batchweigh
import scales

DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "weighlog.db")


class PL4100Driver(unittest.TestCase):
    def read(self, data):
        return list(scales.get_driver("PL4100").readings(io.BytesIO(data)))

    def test_stable_net(self):
        self.assertEqual(self.read(b"ST,NT,+ 1234.56  g\r\n"), [(1234.56, True, True)])

    def test_moving_gross_negative(self):
        self.assertEqual(self.read(b"US,GS,-  212.40  g\r\n"), [(-212.40, False, False)])

    def test_overload_and_garbage(self):
        self.assertEqual(self.read(b"OL,NT,+ 9999.99  g\r\nST,N\xff,+ 12\r\n"), [None, None])


class Arithmetic(unittest.TestCase):
    LOT = {"weight_lb": 400.0, "liquor_ratio": 15}

    def test_fill(self):
        self.assertEqual(batchweigh.liquor_litres(self.LOT), 2720)

    def test_targets(self):
        owf = {"line_no": 1, "basis": "OWF", "amount": 0.25}
        gpl = {"line_no": 2, "basis": "GPL", "amount": 0.5}
        self.assertEqual(batchweigh.target_grams(self.LOT, owf), 453.59)
        self.assertEqual(batchweigh.target_grams(self.LOT, gpl), 1360.0)

    def test_tolerance(self):
        self.assertEqual(batchweigh.tolerance_grams("DYE", 10.0), 0.05)
        self.assertEqual(batchweigh.tolerance_grams("CHEM", 2000.0), 20.0)


class Weighing(unittest.TestCase):
    def test_waits_for_three_steady_readings(self):
        msgs = (b"US,NT,+  498.10  g\r\n" + b"ST,NT,+  499.90  g\r\n" * 2 +
                b"US,NT,+  500.20  g\r\n" + b"ST,NT,+  500.31  g\r\n" * 3)
        readings = scales.get_driver("PL4100").readings(io.BytesIO(msgs))
        self.assertEqual(batchweigh.capture_weight(readings, 500.0, 1.25), 500.31)


class Ticket(unittest.TestCase):
    def test_station_2_lot_prints(self):
        db = batchweigh.connect(DB)
        out = io.StringIO()
        batchweigh.print_ticket(db, "26-02041", out)
        self.assertIn("Ostrander PL-4100", out.getvalue())
        self.assertIn("LOT 26-02041", out.getvalue())


if __name__ == "__main__":
    unittest.main()
