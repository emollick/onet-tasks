"""Checks on the science and the file handling. Run: python -m unittest discover tests"""
import sys
import unittest
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from finder import config as cfg
from finder.genotype import CallError, check_plate, predict, to_cdna
from finder.load import StopBuild, clean_din, resolve_merges
from finder.status import decide

PLAIN = dict(zip(cfg.MARKERS, ("C/C G/G C/C G/G C/C C/C T/T T/T A/G C/C A/G C/T C/T C/C G/G G/G C/C C/C "
                               "A/G G/G C/C C/C A/A").split()))


def calls(**changes):
    return {**PLAIN, **{f"HT24-{k[1:]}": v for k, v in changes.items()}}


def det(din, result, kind="serology", note=""):
    return dict(din=din, result=result, kind=kind, note=note)


class Strand(unittest.TestCase):
    def test_suite3_minus_strand_genes_are_complemented(self):
        self.assertEqual(to_cdna("HT24-05", "GG", 3), "C/C")      # KEL: K-
        self.assertEqual(to_cdna("HT24-02", "CC", 3), "G/G")      # RHCE c.676: E-, not E+
        self.assertEqual(to_cdna("HT24-23", "TT", 3), "A/A")      # HBB: no HbS

    def test_suite3_plus_strand_genes_are_not(self):
        self.assertEqual(to_cdna("HT24-11", "GG", 3), "G/G")
        self.assertEqual(to_cdna("HT24-08", "CC", 3), "C/C")

    def test_both_suites_give_the_same_control(self):
        comp = str.maketrans("ACGT", "TGCA")
        for m, want in cfg.POS_EXPECTED.items():
            raw = want.replace("/", "")
            if cfg.GENE_STRAND[cfg.MARKERS[m][0]] == "-":
                raw = raw.translate(comp)
            self.assertEqual(to_cdna(m, "".join(sorted(raw)), 3), want)
            self.assertEqual(to_cdna(m, want, 2), want)

    def test_nocall_and_nonsense(self):
        self.assertIsNone(to_cdna("HT24-05", "--", 3))
        self.assertIsNone(to_cdna("HT24-05", "NC", 2))
        with self.assertRaises(CallError):
            to_cdna("HT24-05", "A/A", 2)


class Prediction(unittest.TestCase):
    def check(self, ags, **changes):
        got = predict(calls(**changes))
        for a, want in ags.items():
            self.assertEqual(got[a][0], want, f"{a} with {changes}")

    def test_simple_antigens(self):
        self.check({"C": "neg", "c": "pos", "E": "neg", "e": "pos", "K": "neg", "k": "pos", "Jsb": "pos"})
        self.check({"K": "pos", "k": "neg"}, m05="T/T")
        self.check({"Jsa": "pos", "Jsb": "neg"}, m07="C/C")
        self.check({"C": "pos", "c": "neg"}, m01="T/T")
        self.check({"E": "pos", "e": "neg"}, m02="C/C")
        self.check({"Jka": "neg", "Jkb": "pos"}, m11="A/A")
        self.check({"HbS": "pos"}, m23="A/T")

    def test_duffy(self):
        self.check({"Fya": "neg", "Fyb": "neg"}, m08="C/C", m09="A/A")
        self.check({"Fya": "pos", "Fyb": "neg"}, m08="C/T", m09="A/G")
        self.check({"Fya": "neg", "Fyb": "pos"}, m08="C/T", m09="A/A")
        self.check({"Fya": "pos", "Fyb": "weak"}, m10="C/T")
        self.check({"Fya": None, "Fyb": None}, m08=None)
        self.check({"Fya": "neg", "Fyb": None}, m08=None, m09="A/A")

    def test_silenced_s_and_u(self):
        self.check({"S": "neg", "s": "pos", "U": "pos"}, m15="G/T")
        self.check({"S": "neg", "s": "neg", "U": "weak"}, m13="T/T", m15="T/T")
        self.check({"S": "pos", "s": "neg", "U": "pos"}, m13="T/T", m14="C/T")
        self.check({"S": None, "U": None}, m13=None, m14=None, m15=None)
        self.assertIn("missing GYPB", predict(calls(m13=None, m14=None, m15=None))["U"][1])

    def test_big_c_is_not_read_when_r_s_is_present(self):
        self.check({"C": None, "V": "neg", "VS": "pos"}, m03="C/G", m04="G/T")
        self.check({"C": None}, m03="C/G", m04=None)
        self.check({"C": "neg", "V": "pos"}, m03="C/G")


class Status(unittest.TestCase):
    def test_table(self):
        self.assertEqual(decide([])[0], cfg.NOT_TYPED)
        self.assertEqual(decide([det("a", "neg")])[0], cfg.SCREEN)
        self.assertEqual(decide([det("a", "neg"), det("b", "neg")])[0], cfg.CONFIRMED)
        self.assertEqual(decide([det("a", "neg"), det("b", "neg", "genotype")])[0], cfg.CONFIRMED)

    def test_same_donation_twice_is_one_donation(self):
        self.assertEqual(decide([det("a", "neg"), det("a", "neg", "genotype")])[0], cfg.SCREEN)

    def test_two_genotypes_do_not_confirm(self):
        self.assertEqual(decide([det("a", "neg", "genotype"), det("b", "neg", "genotype")])[0], cfg.SCREEN)

    def test_disagreement(self):
        self.assertEqual(decide([det("a", "neg"), det("b", "pos")])[0], cfg.UNRESOLVED)
        fyx = predict(calls(m10="C/T"))["Fyb"]
        self.assertEqual(decide([det("a", "neg"), det("b", fyx[0], "genotype", fyx[1])])[0], cfg.POSITIVE)


class Plates(unittest.TestCase):
    def test_controls(self):
        blank = dict.fromkeys(cfg.MARKERS)
        good = {"G12": ("CTRL-HT-POS", cfg.POS_EXPECTED), "H12": ("NTC", blank)}
        self.assertTrue(check_plate(good)[0])
        self.assertFalse(check_plate({"H12": ("NTC", blank)})[0])
        turned = {"G12": ("CTRL-HT-POS", PLAIN), "H12": ("NTC", PLAIN),
                  "A01": ("x", blank), "B01": ("y", cfg.POS_EXPECTED)}
        ok, why = check_plate(turned)
        self.assertFalse(ok)
        self.assertIn("180", why)


class Files(unittest.TestCase):
    def test_din_forms(self):
        for text in ("W812726253796", "=W81272625379600", "W8127 26 253796 00", "w8127 26 253796"):
            self.assertEqual(clean_din(text), "W812726253796")
        self.assertIsNone(clean_din("NTC"))

    def test_merges_are_replayed_in_order(self):
        cols = ["entry_no", "entry_date", "action", "retired_id", "surviving_id"]
        log = pd.DataFrame([("3", "2026-03-01", "UNMERGE", "D3", "D4"), ("1", "2026-01-01", "MERGE", "D1", "D2"),
                            ("2", "2026-02-01", "MERGE", "D3", "D4"), ("4", "2026-04-01", "MERGE", "D2", "D5")],
                           columns=cols)
        current, undone = resolve_merges(log)
        self.assertEqual([current(d) for d in ("D1", "D2", "D3", "D4")], ["D5", "D5", "D3", "D4"])
        self.assertEqual(len(undone), 1)
        with self.assertRaises(StopBuild):
            resolve_merges(log.iloc[[0]])


if __name__ == "__main__":
    unittest.main()
