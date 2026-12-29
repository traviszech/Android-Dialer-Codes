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
NUMERIC_SEQUENCE = re.compile(r"[*#]*[0-9]+(?:[*#]+[0-9]+)*[*#]*\Z")
SECRET_SCHEME = "android_secret_code"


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


def numeric_key(sequence):
    """Match only literal numeric sequences; never expand templates or guess placeholders."""
    if not NUMERIC_SEQUENCE.fullmatch(sequence):
        return None
    return sequence.replace("*", "").replace("#", "")


def compare(catalog, records):
    known = set(ROW.findall(catalog))
    if not known:
        raise ValueError("No catalog rows found; check the --catalog path.")
    by_digits = defaultdict(set)
    for sequence in known:
        key = numeric_key(sequence)
        if key is not None:
            by_digits[key].add(sequence)
    candidates = defaultdict(lambda: defaultdict(set))
    held = scoped = legacy = 0
    for row in records:
        if not isinstance(row, dict):
            held += 1
            continue
        host, pkg = row.get("secret_code"), row.get("package")
        scheme = row.get("scheme")
        # Do not guess at alphanumeric hosts, long values (potential identifiers),
        # or malformed package names. Explicit non-secret schemes are excluded.
        if not isinstance(host, str) or not HOST.fullmatch(host):
            held += 1
            continue
        if not isinstance(pkg, str) or not PACKAGE.fullmatch(pkg):
            held += 1
            continue
        if scheme == SECRET_SCHEME:
            evidence = "scheme-scoped"
            scoped += 1
        elif scheme is None or scheme == "":
            evidence = "legacy/unscoped"
            legacy += 1
        else:
            held += 1
            continue
        candidates["*#*#" + host + "#*#*"][pkg].add(evidence)

    exact, variants, new = [], [], []
    for candidate in sorted(candidates):
        if candidate in known:
            exact.append(candidate)
        elif numeric_key(candidate) in by_digits:
            variants.append(candidate)
        else:
            new.append(candidate)
    return candidates, by_digits, exact, variants, new, held, scoped, legacy


def render(candidates, by_digits, exact, variants, new, held, scoped, legacy, total):
    lines = [
        "# SecretCodes candidate comparison",
        "",
        "Local review only. No codes were dialed or functionally verified, and nothing was uploaded.",
        "Scheme-scoped means the exporter reported an android_secret_code scheme match;",
        "legacy/unscoped exports may contain unrelated authorities. Neither proves functionality.",
        "Numeric matches ignore star/hash punctuation, including internal separators;",
        "they indicate possible syntax overlap, not identical behavior or interchangeable commands.",
        "Leading zeros are significant. Templates and non-numeric catalog strings are not expanded.",
        "",
        "- Export records: {}".format(total),
        "- Unique numeric candidates: {}".format(len(candidates)),
        "- Exact catalog matches: {}".format(len(exact)),
        "- Possible syntax variants / numeric overlaps: {}".format(len(variants)),
        "- New numeric candidates (no literal catalog digit match): {}".format(len(new)),
        "- Accepted scheme-scoped records: {}".format(scoped),
        "- Accepted legacy/unscoped records: {}".format(legacy),
        "- Records held for manual review: {}".format(held),
        "",
    ]
    for heading, keys, show_overlap in [
        ("New numeric candidates", new, False),
        ("Possible syntax variants / numeric overlaps", variants, True),
        ("Exact existing sequences", exact, False),
    ]:
        lines.extend(["## " + heading, ""])
        if not keys:
            lines.extend(["None.", ""])
            continue
        if show_overlap:
            lines.extend(["| Candidate (unverified) | Catalog numeric overlap(s) | Reported package(s) / evidence |",
                          "| --- | --- | --- |"])
        else:
            lines.extend(["| Candidate (unverified) | Reported package(s) / evidence |", "| --- | --- |"])
        for key in keys:
            packages = ", ".join(
                "{} ({})".format(pkg, ", ".join(sorted(evidence)))
                for pkg, evidence in sorted(candidates[key].items())
            )
            cols = [chr(96) + key + chr(96)]
            if show_overlap:
                matches = sorted(by_digits[numeric_key(key)])
                cols.append(", ".join(chr(96) + item + chr(96) for item in matches))
            cols.append(packages)
            lines.append("| " + " | ".join(cols) + " |")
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
        result = compare(args.catalog.read_text(encoding="utf-8-sig"), records)
        print(render(*result, len(records)), end="")
    except (OSError, ValueError, csv.Error) as exc:
        print("Comparison failed: {}".format(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
