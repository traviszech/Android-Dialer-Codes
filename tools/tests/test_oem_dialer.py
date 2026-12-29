#!/usr/bin/env python3
"""Mock-device tests for OEM-only role selection."""
import importlib.util
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location("dialpad", Path(__file__).resolve().parents[1] / "test_dialpad.py")
dialpad = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dialpad)


class FakeDevice(dialpad.Device):
    def __init__(self, role, system=True, resolved=None):
        self.role = role
        self.system = system
        self.resolved = resolved or role
        self.calls = []

    def shell(self, *args):
        self.calls.append(args)
        if args == ("am", "get-current-user"):
            return "0\n"
        if args == ("pm", "list", "packages", "-s", "--user", "0"):
            return "package:com.samsung.android.dialer\npackage:com.google.android.dialer\n" if self.system else ""
        if args == ("cmd", "role", "get-role-holders", "--user", "0", "android.app.role.DIALER"):
            return self.role + "\n"
        if args[:3] == ("cmd", "package", "resolve-activity"):
            return self.resolved + "/.PhoneActivity\n"
        raise AssertionError(args)


class OemTests(unittest.TestCase):
    def test_samsung_stock_default(self):
        d = FakeDevice("com.samsung.android.dialer")
        self.assertEqual(d.oem_dialer("Samsung"), ("com.samsung.android.dialer", "0"))
        self.assertIn(("-p", "com.samsung.android.dialer"), [args[-2:] for args in d.calls])

    def test_google_default_on_samsung_rejected(self):
        d = FakeDevice("com.google.android.dialer")
        with self.assertRaisesRegex(RuntimeError, "not the default"):
            d.oem_dialer("samsung")
        self.assertFalse(any("resolve-activity" in args for args in d.calls))

    def test_motorola_factory_system_default(self):
        d = FakeDevice("com.google.android.dialer")
        self.assertEqual(d.oem_dialer("motorola"), ("com.google.android.dialer", "0"))

    def test_missing_system_app_rejected(self):
        with self.assertRaisesRegex(RuntimeError, "not an installed system package"):
            FakeDevice("com.samsung.android.dialer", system=False).oem_dialer("samsung")

    def test_wrong_activity_rejected(self):
        with self.assertRaisesRegex(RuntimeError, "does not resolve"):
            FakeDevice("com.samsung.android.dialer", resolved="com.google.android.dialer").oem_dialer("samsung")

    def test_unknown_manufacturer_rejected(self):
        with self.assertRaisesRegex(RuntimeError, "mapping not verified"):
            FakeDevice("com.google.android.dialer").oem_dialer("unknown")


if __name__ == "__main__":
    unittest.main()
