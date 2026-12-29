#!/usr/bin/env python3
"""Compare a local SecretCodes CSV/JSON export with the catalog, without dialing or uploading."""
import argparse
import csv
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

ROW = re.compile(r"^\| \x60([^\x60]+)\x60 \|", re.MULTILINE)
HOST = re.compile(r"[0-9]{1,14}\Z")
PACKAGE = re.compile(r"[A-Za-z][A-Za-z0-9_]*(?:\.[A-Za-z0-9_]+)*\Z")


def read_export(path):
    """Read the structured output of either SecretCodes implementation."""
    with path.open(encoding="utf-8-sig", newline="") as stream:
        if path.suffix.lower() == ".csv":
            reader = csv.DictReader(stream)
            if not {"package", "secret_code"}.issubset(reader.fieldnames or []):
                raise ValueError("Expected package and secret_code CSV columns.")
            return list(reader)
        if path.suffix.lower() == ".json":
            doc = json.load(stream)
            if not isinstance(doc, dict) or not isinstance(doc.get("results"), list):
                raise ValueError("Expected a JSON object with a results array.")
            return doc["results"]
        raise ValueError("Use a SecretCodes --csv or --json export.")


def compare(catalog, records):
    known = set(ROW.findall(catalog))
    if not known:
        raise ValueError("No catalog rows found; check the --catalog path.")
    candidates = defaultdict(set)
    held = 0
    for row in records:
        if not isinstance(row, dict):
            held += 1
            continue
        host, pkg = row.get("secret_code"), row.get("package")
        # Do not guess at alphanumeric hosts, format variants, long numeric
        # values (which could be identifiers), or malformed package strings.
        if not isinstance(host, str) or not HOST.fullmatch(host):
            held += 1
            continue
        if not isinstance(pkg, str) or not PACKAGE.fullmatch(pkg):
            held += 1
            continue
        candidates["*#*#" + host + "#*#*"].add(pkg)
    return candidates, known, held


def render(candidates, known, held, total):
    new = sorted(set(candidates) - known)
    existing = sorted(set(candidates) & known)
    lines = [
        "# SecretCodes candidate comparison",
        "",
        "Local review only. No codes were dialed or verified, and nothing was uploaded.",
        "The exporter may include unrelated package authorities. Confirm the actual",
        "android_secret_code scheme and remove any sensitive values before sharing.",
        "Exact wrapped syntax is compared; other wrappers are not assumed equivalent.",
        "",
        "- Export records: {}".format(total),
        "- Unique numeric candidates: {}".format(len(candidates)),
        "- Not in catalog (exact string): {}".format(len(new)),
        "- Already in catalog: {}".format(len(existing)),
        "- Records held for manual review: {}".format(held),
        "",
    ]
    for heading, keys in [("Potential new sequences", new), ("Existing sequences", existing)]:
        lines.extend(["## " + heading, ""])
        if not keys:
            lines.extend(["None.", ""])
            continue
        lines.extend(["| Candidate (unverified) | Reported package(s) |", "| --- | --- |"])
        for key in keys:
            packages = ", ".join(sorted(candidates[key]))
            lines.append("| " + chr(96) + key + chr(96) + " | " + packages + " |")
        lines.append("")
    lines.extend([
        "Held records are not printed. They remain in your original local export.",
        "Review the source package and firmware before submitting any candidate.",
    ])
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("export", type=Path, help="Local SecretCodes CSV or JSON export")
    parser.add_argument(
        "--catalog", type=Path,
        default=Path(__file__).resolve().parents[1] / "ANDROID_SECRET_CODES_MASTER_LIST.md",
        help="Path to the master Markdown catalog",
    )
    args = parser.parse_args()
    try:
        records = read_export(args.export)
        candidates, known, held = compare(args.catalog.read_text(encoding="utf-8-sig"), records)
        print(render(candidates, known, held, len(records)), end="")
    except (OSError, ValueError, csv.Error) as exc:
        print("Comparison failed: {}".format(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
