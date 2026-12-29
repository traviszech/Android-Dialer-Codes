import csv
import json
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import verify_secretcodes as verifier

META = dict(manufacturer="samsung", model="SM-G998U", android_version="15", build="")
KNOWN = {"*#06#", "*#9999#", "*#*#4636#*#*"}
RECORDS = [
    dict(secret_code=host, package="com.example.system", scheme="android_secret_code")
    for host in ("06", "9999", "4636", "012345", "012345")
] + [
    dict(secret_code="99999999999999999", package="com.example.system", scheme="android_secret_code"),
    dict(secret_code="07", package="com.example.system"),
]


class VerifyTests(unittest.TestCase):
    def test_enter_confirmation(self):
        self.assertTrue(verifier.continue_confirmed(""))
        self.assertTrue(verifier.continue_confirmed("test"))
        self.assertFalse(verifier.continue_confirmed("q"))
        self.assertFalse(verifier.continue_confirmed("no"))

    def test_default_is_review_only_and_deduplicated(self):
        rows, stats = verifier.plan(RECORDS, "", KNOWN, META)
        self.assertEqual(stats["exact_known_skipped"], 1)
        self.assertEqual(stats["held_records"], 1)
        self.assertEqual(stats["eligible"], 0)
        self.assertEqual(len([r for r in rows if r["code"] == "*#*#012345#*#*"]), 1)
        self.assertNotIn("*#*#4636#*#*", [r["code"] for r in rows])
        self.assertTrue(all(not r["eligible"] for r in rows))

    def test_retest_is_explicit_and_exact(self):
        rows, stats = verifier.plan(RECORDS, "", KNOWN, META, retest=True)
        self.assertEqual({r["code"] for r in rows if r["eligible"]}, {"*#06#", "*#9999#"})
        self.assertEqual(stats["eligible"], 2)

    def test_wrong_vendor_and_unscoped_never_eligible(self):
        rows, _ = verifier.plan(RECORDS, "", KNOWN, dict(META, manufacturer="motorola"), True)
        self.assertEqual({r["code"] for r in rows if r["eligible"]}, {"*#06#"})

    def test_mismatch_and_missing_metadata_rejected(self):
        actual = dict(META, build="test")
        verifier.validate_device(META, actual)
        for invalid in (dict(META, model="other"), dict(META, android_version=""),
                        dict(META, build="different")):
            with self.assertRaises(ValueError):
                verifier.validate_device(invalid, actual)

    def test_working_report_and_resume(self):
        rows, stats = verifier.plan(RECORDS, "", KNOWN, META, True)
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            session = {"rows": rows}
            actual = dict(META, build="test")
            args = SimpleNamespace(serial=None, prepare_seconds=12, standard=False, notes=False)
            device = Mock()
            device.oem_dialer.return_value = ("com.samsung.android.dialer", "0")
            device.foreground.return_value = "com.samsung.android.dialer/.Phone"
            with patch.object(verifier.dialpad, "Device", return_value=device), \
                 patch.object(verifier, "get_metadata", return_value=actual), \
                 patch.object(verifier.dialpad, "wait_for_ready_dialpad", return_value=("before", {})), \
                 patch.object(verifier.dialpad, "enter_approved_code") as enter, \
                 patch.object(verifier.time, "sleep"), \
                 patch("builtins.input", side_effect=["", "y", "q"]):
                verifier.execute(args, directory, session, rows, META)
                self.assertEqual([call.args[1] for call in enter.call_args_list], ["*#06#", "*#9999#"])
            with (directory / "findings_working.csv").open(newline="") as stream:
                self.assertEqual([r["code"] for r in csv.DictReader(stream)], ["*#06#"])
            saved = json.loads((directory / "session.json").read_text())
            with patch.object(verifier.dialpad, "Device", return_value=device), \
                 patch.object(verifier, "get_metadata", return_value=actual), \
                 patch.object(verifier.dialpad, "wait_for_ready_dialpad", return_value=("before", {})), \
                 patch.object(verifier.dialpad, "enter_approved_code") as enter, \
                 patch.object(verifier.time, "sleep"), \
                 patch("builtins.input", side_effect=["", "y"]):
                verifier.execute(args, directory, saved, rows, META)
                self.assertEqual([call.args[1] for call in enter.call_args_list], ["*#9999#"])
            with (directory / "findings_working.csv").open(newline="") as stream:
                self.assertEqual({r["code"] for r in csv.DictReader(stream)}, {"*#06#", "*#9999#"})

    def test_no_eligible_never_touches_adb(self):
        rows, _ = verifier.plan(RECORDS, "", KNOWN, META)
        with patch.object(verifier.dialpad, "Device") as device:
            verifier.execute(SimpleNamespace(), Path("."), {"rows": rows}, rows, META)
            device.assert_not_called()

    def test_tampered_session_cannot_promote_unknown(self):
        rows, _ = verifier.plan(RECORDS, "", KNOWN, META)
        tampered = [dict(row, eligible=True) for row in rows]
        with patch.object(verifier.dialpad, "Device") as device:
            verifier.execute(SimpleNamespace(), Path("."), {"rows": tampered}, rows, META)
            device.assert_not_called()


if __name__ == "__main__":
    unittest.main()
