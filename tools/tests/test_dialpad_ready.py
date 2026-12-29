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
POSITIONS = {"*": (10, 20)}


class Device:
    def __init__(self, fields):
        self.fields = iter(fields)
    def foreground(self):
        return ACTIVITY
    def hierarchy(self):
        return next(self.fields)


class ReadyTests(unittest.TestCase):
    def test_lowercase_and_uppercase_confirmation(self):
        for text in ("test", "TEST", " Test ", "tEsT"):
            self.assertTrue(dialpad.confirmed(text))
        for text in ("", "yes", "test123"):
            self.assertFalse(dialpad.confirmed(text))

    def test_ready_immediately_without_sleep(self):
        with patch.object(dialpad, "keypad", return_value=POSITIONS), \
             patch.object(dialpad, "dialed_digits", side_effect=lambda obj, pkg: obj), \
             patch.object(dialpad.time, "sleep") as sleep:
            self.assertEqual(dialpad.wait_for_ready_dialpad(Device([""]), PACKAGE, 12), (ACTIVITY, POSITIONS))
            sleep.assert_not_called()

    def test_retries_until_digits_are_cleared(self):
        with patch.object(dialpad, "keypad", return_value=POSITIONS), \
             patch.object(dialpad, "dialed_digits", side_effect=lambda obj, pkg: obj), \
             patch.object(dialpad.time, "sleep") as sleep:
            self.assertEqual(dialpad.wait_for_ready_dialpad(Device(["123", ""]), PACKAGE, 12), (ACTIVITY, POSITIONS))
            sleep.assert_called_once()

    def test_nonempty_timeout_is_safe(self):
        with patch.object(dialpad, "keypad", return_value=POSITIONS), \
             patch.object(dialpad, "dialed_digits", return_value="123"), \
             patch.object(dialpad.time, "monotonic", side_effect=[0, 12]), \
             patch.object(dialpad.time, "sleep") as sleep:
            with self.assertRaisesRegex(RuntimeError, "not empty"):
                dialpad.wait_for_ready_dialpad(Device(["123"]), PACKAGE, 12)
            sleep.assert_not_called()

if __name__ == "__main__":
    unittest.main()
