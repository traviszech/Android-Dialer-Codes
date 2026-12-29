#!/usr/bin/env python3
"""No-device regression tests for dialpad input interpretation."""
import importlib.util
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

spec = importlib.util.spec_from_file_location("dialpad", Path(__file__).resolve().parents[1] / "test_dialpad.py")
dialpad = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dialpad)


class DialpadFieldTests(unittest.TestCase):
    def test_blank_and_invisible_formatting(self):
        for value in ("", "  ", "\u200e", "\u200f\u200b ", "\u2066\u2069"):
            with self.subTest(value=repr(value)):
                self.assertEqual(dialpad.normalize_dialed_field(value), "")

    def test_recognized_empty_labels(self):
        for value in ("Enter a phone number", " Phone number ", "No digits entered"):
            self.assertEqual(dialpad.normalize_dialed_field(value), "")
        self.assertEqual(dialpad.normalize_dialed_field("Numéro de téléphone", "Numéro de téléphone"), "")

    def test_actual_digits_and_prefix(self):
        for value, expected in [("0", "0"), ("\u200e*#0", "*#0"), ("12 34", "1234"), ("#06#", "#06#")]:
            self.assertEqual(dialpad.normalize_dialed_field(value), expected)
        self.assertEqual(dialpad.normalize_dialed_field("123", "123"), "123")

    def test_unknown_content_not_assumed_empty(self):
        for value in ("unrecognized text", "Phone number 123", "Emergency call", "123-456"):
            with self.assertRaises(RuntimeError):
                dialpad.normalize_dialed_field(value)
        with self.assertRaises(RuntimeError):
            dialpad.normalize_dialed_field("Number 123", "Number 123")

    def test_xml_field(self):
        package = "com.google.android.dialer"
        root = ET.Element("hierarchy")
        node = ET.SubElement(root, "node", {
            "package": package, "class": "android.widget.EditText",
            "enabled": "true", "resource-id": package + ":id/digits",
            "text": "Enter a phone number",
        })
        self.assertEqual(dialpad.dialed_digits(root, package), "")
        node.set("text", "\u200e*#0")
        self.assertEqual(dialpad.dialed_digits(root, package), "*#0")
        node.set("text", "1234")
        self.assertEqual(dialpad.dialed_digits(root, package), "1234")


if __name__ == "__main__":
    unittest.main()
