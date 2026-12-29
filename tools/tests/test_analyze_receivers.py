import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import analyze_receivers as a

PACKAGE = "com.example.test"
COMPONENT = PACKAGE + "/.TestReceiver"
ACTION = a.ACTIONS[2]
NS = "http://schemas.android.com/apk/res/android"


class AnalyzerTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.addCleanup(self.tmp.cleanup)

    def manifest(self, filters):
        p = self.root / "AndroidManifest.xml"
        p.write_text(f'<manifest xmlns:android="{NS}" package="{PACKAGE}"><application>'
                     '<receiver android:name=".TestReceiver">' + filters + '</receiver></application></manifest>')
        return p

    def filter(self, host, action=ACTION, scheme="android_secret_code"):
        return (f'<intent-filter><action android:name="{action}"/>'
                f'<data android:scheme="{scheme}"/>{host}</intent-filter>')

    def test_exact_filter(self):
        p = self.manifest(self.filter('<data android:host="0000"/>'))
        self.assertEqual(a.manifest_evidence([p], PACKAGE, COMPONENT, ACTION, "0000"), "literal_host")

    def test_cross_filter_not_exact(self):
        p = self.manifest(self.filter('<data android:host="0000"/>', scheme="other")
                          + self.filter('<data android:host="1234"/>'))
        self.assertEqual(a.manifest_evidence([p], PACKAGE, COMPONENT, ACTION, "0000"),
                         "no_matching_filter_in_decoded_manifest")

    def test_wildcard_and_scheme_only(self):
        p = self.manifest(self.filter('<data android:host="*"/>') + self.filter(""))
        self.assertEqual(a.manifest_evidence([p], PACKAGE, COMPONENT, ACTION, "0000"),
                         "pattern_or_resource_host; scheme_without_host")

    def test_source_literal_preserves_zeros(self):
        p = self.root / "sources/com/example/test/TestReceiver.java"
        p.parent.mkdir(parents=True)
        p.write_text('void onReceive() {\nString x = "0000";\nString y = "10000";\n}')
        status, _, hits, entry = a.inspect_source([self.root], PACKAGE, COMPONENT, "0000")
        self.assertEqual(status, "receiver_class_literal_lead")
        self.assertTrue(hits.endswith(":2"))
        self.assertTrue(entry.endswith(":1"))
        self.assertEqual(a.inspect_source([self.root], PACKAGE, COMPONENT, "00")[0],
                         "receiver_class_found_no_exact_string_literal")

    def test_real_report_selection(self):
        reports = list((Path(__file__).resolve().parents[1] / "research/observations").glob("SM-G998U*.csv"))
        if not reports:
            self.skipTest("Observation fixture missing")
        chosen = {"*#*#0000#*#*", "*#*#278837#*#*", "*#*#4943#*#*"}
        rows, meta = a.read_candidates(reports[0], "com.sec.android.app.factorykeystring", chosen)
        self.assertEqual({r[0] for r in rows}, chosen)
        self.assertEqual(meta["model"], "SM-G998U")
        self.assertTrue(all("Version_Receiver" in r[1] for r in rows))


if __name__ == "__main__":
    unittest.main()
