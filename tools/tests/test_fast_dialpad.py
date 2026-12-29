#!/usr/bin/env python3
import importlib.util
import unittest
from unittest.mock import patch
from pathlib import Path

spec = importlib.util.spec_from_file_location("dialpad", Path(__file__).resolve().parents[1] / "test_dialpad.py")
dialpad = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dialpad)

PACKAGE = "com.samsung.android.dialer"
ACTIVITY = PACKAGE + "/.DialpadActivity"
POSITIONS = {digit: (i, i + 1) for i, digit in enumerate("123456789*0#")}

class Fake:
    def __init__(self, bad_at=None, changed_at=None):
        self.taps = []
        self.checked = []
        self.bad_at = bad_at
        self.changed_at = changed_at
    def foreground(self):
        return "other/.Activity" if len(self.taps) == self.changed_at else ACTIVITY
    def hierarchy(self):
        self.checked.append(len(self.taps))
        return self
    def shell(self, *args):
        assert args[:2] == ("input", "tap")
        coord = tuple(map(int, args[2:]))
        self.taps.append(next(k for k,v in POSITIONS.items() if v == coord))
    def digits(self):
        return "unmappable" if len(self.taps) == self.bad_at else "".join(self.taps)

class FastTests(unittest.TestCase):
    def enter(self, fake, fast, code="*#06#"):
        with patch.object(dialpad, "keypad", return_value=POSITIONS), \
             patch.object(dialpad, "dialed_digits", side_effect=lambda obj, pkg: obj.digits()), \
             patch.object(dialpad.time, "sleep") as pause:
            dialpad.enter_approved_code(fake, code, POSITIONS, PACKAGE, ACTIVITY, fast)
            self.assertEqual([c.args for c in pause.call_args_list], [(0.25,)] * (len(code)-1))

    def test_standard_checks_all_prefixes(self):
        f = Fake()
        self.enter(f, False)
        self.assertEqual("".join(f.taps), "*#06#")
        self.assertEqual(f.checked, [1,2,3,4])

    def test_fast_checks_first_and_final_prefix(self):
        f = Fake()
        self.enter(f, True)
        self.assertEqual("".join(f.taps), "*#06#")
        self.assertEqual(f.checked, [1,4])

    def test_bad_first_digit_stops(self):
        f = Fake(bad_at=1)
        with self.assertRaisesRegex(RuntimeError, "prefix differs"):
            self.enter(f, True)
        self.assertEqual("".join(f.taps), "*")

    def test_bad_middle_digit_prevents_final_trigger(self):
        f = Fake(bad_at=4)
        with self.assertRaisesRegex(RuntimeError, "prefix differs"):
            self.enter(f, True)
        self.assertEqual("".join(f.taps), "*#06")

    def test_activity_change_stops_mid_sequence(self):
        f = Fake(changed_at=2)
        with self.assertRaisesRegex(RuntimeError, "activity changed"):
            self.enter(f, True)
        self.assertEqual("".join(f.taps), "*#")

    def test_unknown_code_never_tapped(self):
        f = Fake()
        with self.assertRaises(ValueError):
            self.enter(f, True, "*#999#")
        self.assertEqual(f.taps, [])

if __name__ == "__main__":
    unittest.main()
