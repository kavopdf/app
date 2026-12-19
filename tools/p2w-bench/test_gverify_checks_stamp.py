#!/usr/bin/env python3
"""The check stamp is its own key, is stable across clones, and moves on an edit.

WHY THIS EXISTS
  `checks` meant two things in the gverify store: the dict of per-check results on a record that
  carries them, and a "%d-%d" size-mtime fingerprint on a record that does not. Measured 19 Dec:
  0 of 244 google records carried a per-check `18_displacement` detail - so the displacement data
  the next arm was told to fit against did not exist - and 244 of 244 read as "measured against an
  older check" on a clone where not one line of verify_google.py had changed.

  This test pins all four properties the repair depends on:
    1. the stamp is a content hash, so a fresh mtime does not move it;
    2. a real edit does move it;
    3. a record that carries per-check results still gets stamped, under its own key;
    4. a legacy record that carries the old string under `checks` is still read (no past verdict
       changes state), and a legacy record with a dict under `checks` reads as unstamped, not as
       current.
"""
import json, os, shutil, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gverify


class CheckStamp(unittest.TestCase):
    def test_stable_across_mtime(self):
        p = os.path.join(HERE, "verify_google.py")
        before = gverify._checks_now()
        os.utime(p, None)                      # what a clone does: same bytes, new mtime
        self.assertEqual(before, gverify._checks_now())

    def test_moves_on_an_edit(self):
        p = os.path.join(HERE, "verify_google.py")
        before = gverify._checks_now()
        bak = tempfile.mktemp()
        shutil.copy(p, bak)
        try:
            with open(p, "a", encoding="utf-8") as f:
                f.write("\n# stamp test\n")
            self.assertNotEqual(before, gverify._checks_now())
        finally:
            shutil.copy(bak, p)
            os.unlink(bak)
            os.utime(p, None)
        self.assertEqual(before, gverify._checks_now())

    def test_a_record_with_results_is_still_stamped(self):
        d = tempfile.mkdtemp()
        old = gverify.RES
        try:
            gverify.RES = d
            rec = {"doc": "x", "checks": {"01_page_count": {"ok": True}}}
            gverify._write("x", rec)
            got = json.load(open(os.path.join(d, "x.json")))
            self.assertEqual(got["checks"], {"01_page_count": {"ok": True}})
            self.assertEqual(got["checks_stamp"], gverify._checks_now())
        finally:
            gverify.RES = old
            shutil.rmtree(d, ignore_errors=True)

    def test_legacy_string_is_read_and_legacy_dict_is_unstamped(self):
        d = tempfile.mkdtemp()
        old = gverify.RES
        try:
            gverify.RES = d
            json.dump({"doc": "a", "checks": gverify._checks_now()},
                      open(os.path.join(d, "a.json"), "w"))
            json.dump({"doc": "b", "checks": {"01_page_count": {"ok": True}}},
                      open(os.path.join(d, "b.json"), "w"))
            n, names, why = gverify.stale_by_check()
            self.assertNotIn("a", names)          # a legacy string that matches is current
            self.assertIn("b", names)             # a dict with no stamp is not
        finally:
            gverify.RES = old
            shutil.rmtree(d, ignore_errors=True)


if __name__ == "__main__":
    unittest.main(verbosity=2)
