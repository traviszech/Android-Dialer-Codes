import csv
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import research_secretcodes as research
import compare_secretcodes as compare

META = dict(manufacturer="samsung",model="SM-G998U",android_version="15",build="test")


class ResearchTests(unittest.TestCase):
    def test_receiver_parsing(self):
        self.assertEqual(research.parse_receivers("2 receivers found:\ncom.one/.Receiver\ncom.two/com.two.R\n"),
                         {"com.one/.Receiver","com.two/com.two.R"})
        self.assertEqual(research.parse_receivers("No receivers found"), set())
        self.assertEqual(research.parse_receivers("com.one/.Receiver"), {"com.one/.Receiver"})
        for text in ("", "Unknown command", "Permission denied", "Error"):
            with self.assertRaises(ValueError):
                research.parse_receivers(text)

    def test_query_is_resolution_only(self):
        device = Mock()
        device.shell.return_value = "com.one/.Receiver"
        research.query(device,"0","0000",research.ACTIONS[0])
        device.shell.assert_called_once_with("cmd","package","query-receivers","--components",
                                            "--user","0","-a",research.ACTIONS[0],
                                            "-d","android_secret_code://0000")
        for bad in ("123;id", "a", "000000000000000000"):
            with self.assertRaises(ValueError):
                research.query(device,"0",bad,research.ACTIONS[0])

    def test_filtering_and_exact_package(self):
        records = [dict(secret_code=host, package=pkg, scheme="android_secret_code")
                   for host,pkg in (("0000","com.one"),("0000","com.one"),
                                    ("0000","com.two"),("06","com.one"),("4636","com.one"))]
        result = compare.compare("", records, {"*#06#", "*#*#4636#*#*"})
        rows = research.create_rows(result, META, {}, False)
        self.assertEqual(len(rows),2)
        self.assertTrue(all(r["code"]=="*#*#0000#*#*" for r in rows))
        self.assertEqual(len(research.create_rows(result,META,{},True)),3)
        device = Mock()
        device.shell.side_effect = ["com.one/.Receiver\ncom.other/.Receiver","No receivers found","No receivers found"]
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)/"report.csv"
            research.inspect(device,"0",rows,path)
            with path.open(newline="") as stream:
                saved = {r["reported_package"]:r for r in csv.DictReader(stream)}
            self.assertEqual(saved["com.one"]["receiver_status"],"matching_receiver")
            self.assertEqual(saved["com.two"]["receiver_status"],"not_resolved")
            self.assertNotIn("com.other", saved["com.one"]["modern_receivers"])
            self.assertEqual(saved["com.one"]["risk"],"unassessed")
        self.assertEqual(device.shell.call_count,3)

    def test_samsung_specific_receiver_is_reported_separately(self):
        device = Mock()
        device.shell.side_effect = ["No receivers found", "No receivers found", "com.one/.Receiver"]
        rec = [{"secret_code":"0000","package":"com.one","scheme":"android_secret_code"}]
        rows = research.create_rows(compare.compare("",rec,{"*#06#"}), META,{},False)
        with tempfile.TemporaryDirectory() as tmp:
            research.inspect(device,"0",rows,Path(tmp)/"report.csv")
        self.assertEqual(rows[0]["receiver_status"],"matching_receiver")
        self.assertEqual(rows[0]["samsung_receivers"],"com.one/.Receiver")
        self.assertEqual(rows[0]["modern_receivers"],"")
        self.assertEqual(device.shell.call_args.args[-3],"com.samsung.android.action.SECRET_CODE")

    def test_other_manufacturers_only_query_android_actions(self):
        device = Mock()
        device.shell.side_effect = ["No receivers found", "No receivers found"]
        rec = [{"secret_code":"0000","package":"com.one","scheme":"android_secret_code"}]
        rows = research.create_rows(compare.compare("",rec,{"*#06#"}), dict(META,manufacturer="motorola"),{},False)
        with tempfile.TemporaryDirectory() as tmp:
            research.inspect(device,"0",rows,Path(tmp)/"report.csv")
        self.assertEqual(device.shell.call_count,2)
        self.assertEqual(rows[0]["receiver_status"],"not_resolved")

    def test_unknown_output_is_not_absence(self):
        device = Mock()
        device.shell.side_effect = ["Permission denied","No receivers found","No receivers found"]
        rec = [{"secret_code":"0000","package":"com.one","scheme":"android_secret_code"}]
        rows = research.create_rows(compare.compare("",rec,{"*#06#"}), META,{},False)
        with tempfile.TemporaryDirectory() as tmp:
            research.inspect(device,"0",rows,Path(tmp)/"report.csv")
        self.assertEqual(rows[0]["receiver_status"],"query_error")


if __name__ == "__main__":
    unittest.main()
