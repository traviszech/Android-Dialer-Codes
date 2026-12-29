#!/usr/bin/env python3
"""Compare a local SecretCodes CSV/JSON export with the catalog, without dialing or uploading."""
import argparse
import csv
import json
import re
import sys
from collections import defaultdict
from pathlib import Path
from urllib.request import urlopen
from urllib.error import URLError
from datetime import datetime, timezone

ROW = re.compile(r"^\| \x60([^\x60]+)\x60 \|", re.MULTILINE)
HOST = re.compile(r"[0-9]{1,14}\Z")
PACKAGE = re.compile(r"[A-Za-z][A-Za-z0-9_]*(?:\.[A-Za-z0-9_]+)*\Z")
NUMERIC_SEQUENCE = re.compile(r"[*#]*[0-9]+(?:[*#]+[0-9]+)*[*#]*\Z")
SECRET_SCHEME = "android_secret_code"
ROOT = Path(__file__).resolve().parents[1]
KNOWN_URL = "https://raw.githubusercontent.com/traviszech/Android-Dialer-Codes/main/KNOWN_CODES.txt"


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


def compare(catalog, records, known_codes=()):
    known = set(ROW.findall(catalog)) | set(known_codes)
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



def parse_index(text):
    """One literal catalog entry per line; # is part of many codes, not a comment."""
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    if not lines or any(len(line) > 128 or not re.fullmatch(r"[A-Za-z0-9*#+.= /\\\[\]]+", line) or not any(c.isdigit() for c in line) for line in lines):
        raise ValueError("Invalid known-code index.")
    if len(lines) != len(set(lines)):
        raise ValueError("Duplicate entries in known-code index.")
    return set(lines)


def load_known(path, refresh=False):
    """Use the cloned index or fetch it when absent. Never execute downloaded data."""
    if refresh or not path.is_file():
        try:
            with urlopen(KNOWN_URL, timeout=10) as response:
                payload = response.read(128 * 1024 + 1)
            if len(payload) > 128 * 1024:
                raise ValueError("Known-code index is unexpectedly large.")
            known = parse_index(payload.decode("utf-8-sig"))
            print("Known-code index: {} entries (GitHub)".format(len(known)), file=sys.stderr)
            return known
        except (OSError, ValueError, URLError) as exc:
            if refresh:
                raise ValueError("Known-code refresh failed: {}".format(exc)) from exc
            print("Could not fetch index; using local Markdown catalog if available: {}".format(exc), file=sys.stderr)
            return set()
    known = parse_index(path.read_text(encoding="utf-8-sig"))
    print("Known-code index: {} entries ({})".format(len(known), path), file=sys.stderr)
    return known


METADATA = {
    "manufacturer": ("manufacturer", "brand"),
    "model": ("model", "device_model"),
    "android_version": ("android_version", "os_version", "android", "version"),
    "build": ("build", "build_id", "build_number", "firmware"),
}


def export_metadata(path, records):
    """Keep only non-identifying device metadata; do not copy serials or ADB endpoints."""
    sources = [row for row in records if isinstance(row, dict)]
    if path.suffix.lower() == ".json":
        with path.open(encoding="utf-8-sig") as stream:
            doc = json.load(stream)
        for value in (doc, doc.get("device"), doc.get("metadata"), doc.get("device_info")):
            if isinstance(value, dict):
                sources.append(value)
    metadata = {}
    for field, aliases in METADATA.items():
        values = {str(row[key]).strip() for row in sources for key in aliases
                  if isinstance(row.get(key), (str, int)) and str(row[key]).strip()}
        metadata[field] = next(iter(values)) if len(values) == 1 else ""
    return metadata


def csv_safe(value):
    """Prevent spreadsheet formula interpretation of metadata and notes."""
    value = str(value)
    return "'" + value if value.lstrip().startswith(("=", "+", "-", "@")) else value


def write_review(path, working_path, result, metadata, record=False):
    candidates, by_digits, exact, variants, new, *_ = result
    fields = ["code", "classification", "catalog_overlap", "packages", "evidence",
              "manufacturer", "model", "android_version", "build", "result", "observed_utc", "notes"]
    rows = []
    for candidate in new + variants:
        package_map = candidates[candidate]
        overlap = sorted(by_digits.get(numeric_key(candidate), ()))
        rows.append(dict(code=candidate, classification="syntax_overlap" if overlap else "new_candidate",
                         catalog_overlap="; ".join(overlap), packages="; ".join(sorted(package_map)),
                         evidence="; ".join(sorted(set().union(*package_map.values()))),
                         result="unverified", observed_utc="", notes="", **metadata))
    if path.resolve() == working_path.resolve() or path.exists() or working_path.exists():
        raise ValueError("Choose two distinct, unused output filenames.")
    if record:
        print("Record previously observed results only. This tool never dials codes.\n"
              "y=working, n=no observed response, u=unverified, q=save and quit.", file=sys.stderr)
        for i, row in enumerate(rows, 1):
            try:
                while True:
                    answer = input("[{}/{}] {} ({}): ".format(i, len(rows), row["code"], row["classification"])).strip().lower()
                    if answer in ("y", "n", "u", "q", ""):
                        break
                if answer == "q":
                    break
                if answer in ("y", "n"):
                    row["result"] = "working" if answer == "y" else "no_response"
                    row["observed_utc"] = datetime.now(timezone.utc).isoformat()
            except (EOFError, KeyboardInterrupt):
                break
    for output, selected in ((path, rows), (working_path, [row for row in rows if row["result"] == "working"])):
        with output.open("x", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=fields)
            writer.writeheader()
            writer.writerows({key: csv_safe(value) for key, value in row.items()} for row in selected)
        print("Saved {} records to {}".format(len(selected), output), file=sys.stderr)
    print("Skipped {} exact known codes; syntax overlaps remain separately labeled.".format(len(exact)), file=sys.stderr)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("export", type=Path, help="Local SecretCodes CSV or JSON export")
    parser.add_argument(
        "--catalog", type=Path,
        default=None,
        help="Path to the master Markdown catalog",
    )
    parser.add_argument("--known", type=Path, default=ROOT / "KNOWN_CODES.txt", help="Local known-code index")
    parser.add_argument("--refresh-known", action="store_true", help="Fetch the current index from GitHub")
    parser.add_argument("--review-csv", type=Path, help="Write a deduplicated review queue, excluding exact known codes")
    parser.add_argument("--record-results", action="store_true", help="Record prior observations interactively; no dialing")
    parser.add_argument("--manufacturer", help="Override manufacturer if missing in the export")
    parser.add_argument("--model", help="Override model if missing in the export")
    parser.add_argument("--android-version", help="Override Android version if missing in the export")
    parser.add_argument("--build", help="Override firmware/build if missing in the export")
    args = parser.parse_args()
    if args.record_results and not args.review_csv:
        parser.error("--record-results requires --review-csv")
    try:
        records = read_export(args.export)
        catalog_path = args.catalog or ROOT / "ANDROID_SECRET_CODES_MASTER_LIST.md"
        catalog = catalog_path.read_text(encoding="utf-8-sig") if catalog_path.is_file() else ""
        if args.catalog is not None and not catalog:
            raise ValueError("Cannot read the specified catalog.")
        # An explicit custom catalog remains isolated unless refresh is requested.
        known = load_known(args.known, args.refresh_known) if args.catalog is None or args.refresh_known else set()
        result = compare(catalog, records, known)
        print(render(*result, len(records)), end="")
        if args.review_csv:
            metadata = export_metadata(args.export, records)
            for field in METADATA:
                if getattr(args, field) is not None:
                    metadata[field] = getattr(args, field)
            working = args.review_csv.with_name(args.review_csv.stem + "_working.csv")
            write_review(args.review_csv, working, result, metadata, args.record_results)
    except (OSError, ValueError, csv.Error) as exc:
        print("Comparison failed: {}".format(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
