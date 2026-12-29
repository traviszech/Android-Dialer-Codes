#!/usr/bin/env python3
"""Research extracted Android secret-code receivers without broadcasting or dialing."""
import argparse
import csv
import json
import re
import sys
import tempfile
from datetime import datetime
from pathlib import Path

import compare_secretcodes as compare
import test_dialpad as dialpad
import verify_secretcodes as verify

ROOT = Path(__file__).resolve().parent
ACTIONS = ("android.telephony.action.SECRET_CODE", "android.provider.Telephony.SECRET_CODE",
           "com.samsung.android.action.SECRET_CODE")
COMPONENT = re.compile(r"[A-Za-z][A-Za-z0-9_.]*/[A-Za-z0-9_.$]+\Z")
HEADER = re.compile(r"\d+ receivers? found:?\Z", re.I)
FIELDS = ("code", "classification", "reported_package", "export_evidence", "risk",
          "function_hypothesis", "research_evidence", "sources", "manufacturer",
          "model", "android_version", "build", "receiver_status", "modern_receivers",
          "legacy_receivers", "samsung_receivers", "observed_utc")


def parse_receivers(output):
    """Strict parser: unfamiliar output is an error, not evidence of absence."""
    receivers = set()
    lines = output.strip().splitlines()
    if not lines:
        raise ValueError("Empty receiver query response.")
    for line in lines:
        line = line.strip()
        if not line or HEADER.fullmatch(line) or line.casefold() in {
            "no receivers found", "no receivers found.", "no receivers found:"
        }:
            continue
        if COMPONENT.fullmatch(line):
            receivers.add(line)
        else:
            raise ValueError("Unrecognized receiver query response.")
    if not receivers and not any("receivers found" in s.casefold() for s in lines):
        raise ValueError("No recognized receiver result.")
    return receivers


def query(device, user, host, action):
    if not compare.HOST.fullmatch(host) or action not in ACTIONS or not re.fullmatch(r"\d+", user):
        raise ValueError("Invalid receiver query parameters.")
    return parse_receivers(device.shell("cmd", "package", "query-receivers",
                                        "--components", "--user", user, "-a", action,
                                        "-d", "android_secret_code://" + host))


def package_category(package):
    p = package.casefold()
    if any(s in p for s in ("rilservice", "telephony", "telecom", "ims", "servicemode", "carrier", "cidmanager")):
        return "Telephony/service package; function unknown."
    if any(s in p for s in ("factory", "hwmodule", "facat", "automation")):
        return "Factory or hardware package; function unknown."
    if any(s in p for s in ("bluetooth", "wlan", "uwb", "esim", "omc", "omadm", "wssync")):
        return "Connectivity or provisioning-related package; function unknown."
    return "No function established from package name."


def create_rows(result, metadata, research, include_overlaps):
    candidates, _, _, variants, new, *_ = result
    rows = []
    for code in new + (variants if include_overlaps else []):
        item = research.get(code, {})
        for package, evidence in sorted(candidates[code].items()):
            rows.append(dict(code=code, classification="syntax_overlap" if code in variants else "new_candidate",
                             reported_package=package, export_evidence="; ".join(sorted(evidence)),
                             risk=item.get("risk", "unassessed"),
                             function_hypothesis=item.get("hypothesis", package_category(package)),
                             research_evidence=item.get("evidence", "package_association_only"),
                             sources="; ".join(item.get("sources", [])), **metadata,
                             receiver_status="not_checked", modern_receivers="", legacy_receivers="", samsung_receivers="",
                             observed_utc=""))
    return rows


def save(path, rows):
    def writer(stream):
        out = csv.DictWriter(stream, fieldnames=FIELDS)
        out.writeheader()
        out.writerows({k: compare.csv_safe(row[k]) for k in FIELDS} for row in rows)
    verify.atomic_write(path, writer)


def inspect(device, user, rows, report):
    grouped = {}
    for row in rows:
        grouped.setdefault(row["code"], []).append(row)
    failures = 0
    for i, (code, group) in enumerate(grouped.items(), 1):
        host = compare.numeric_key(code)
        results = []
        actions = ACTIONS if group[0]["manufacturer"].casefold() == "samsung" else ACTIONS[:2]
        for action in actions:
            try:
                results.append(query(device, user, host, action))
            except (RuntimeError, ValueError):
                results.append(None)
        all_failed = all(value is None for value in results)
        if len(results) == 2:
            results.append(set())  # Samsung-specific action not queried on other manufacturers.
        for row in group:
            pkg = row["reported_package"]
            matches = [None if values is None else sorted(v for v in values if v.split("/", 1)[0] == pkg)
                       for values in results]
            row["modern_receivers"], row["legacy_receivers"], row["samsung_receivers"] = (
                "; ".join(m or []) for m in matches)
            row["receiver_status"] = ("matching_receiver" if any(matches) else
                                      "query_error" if None in matches else "not_resolved")
            row["observed_utc"] = verify.now()
        save(report, rows)
        print("[{}/{}] {} — {}".format(i, len(grouped), code,
              ", ".join(sorted({r["receiver_status"] for r in group}))), flush=True)
        failures = failures + 1 if all_failed else 0
        if failures >= 3:
            raise RuntimeError("Repeated receiver-query errors; stopping. Existing report retained.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("export", type=Path)
    parser.add_argument("--output-dir", type=Path, default=Path.cwd())
    parser.add_argument("--refresh-known", action="store_true")
    parser.add_argument("--include-overlaps", action="store_true")
    parser.add_argument("--serial", help="Select an already-authorized ADB device")
    parser.add_argument("--check-receivers", action="store_true", help="Read-only package-manager queries; no intents dispatched")
    args = parser.parse_args()
    try:
        records = compare.read_export(args.export)
        metadata = compare.export_metadata(args.export, records)
        catalog, known = verify.catalog_data(args.refresh_known)
        result = compare.compare(catalog, records, known)
        research = json.loads((ROOT / "research" / "candidate_evidence.json").read_text(encoding="utf-8"))["entries"]
        rows = create_rows(result, metadata, research, args.include_overlaps)
        args.output_dir.mkdir(parents=True, exist_ok=True)
        out = Path(tempfile.mkdtemp(prefix="SecretCodes_Research_" + datetime.now().strftime("%Y%m%d_%H%M%S") + "_",
                                    dir=args.output_dir)) / "receiver_research.csv"
        save(out, rows)
        print("Research report: " + str(out), flush=True)
        print("Unique candidates: {}; package records: {}; exact known skipped: {}.".format(
            len({r["code"] for r in rows}), len(rows), len(result[2])))
        if args.check_receivers and rows:
            device = dialpad.Device(args.serial)
            actual = verify.get_metadata(device)
            verify.validate_device(metadata, actual)
            user = device.shell("am", "get-current-user").strip()
            if not re.fullmatch(r"\d+", user):
                raise ValueError("Cannot identify active Android user.")
            for row in rows:
                row.update(actual)
            save(out, rows)
            print("Querying receiver resolution only. No dialer, broadcast, calls, or settings changes.")
            inspect(device, user, rows, out)
        else:
            print("Local research only; no ADB queries.")
        print("Matching receivers establish resolvability, not exact-filter registration or function.")
        print("No candidate is automatically approved by this report.")
        return 0
    except (OSError, ValueError, RuntimeError, KeyError, TypeError, csv.Error,
            KeyboardInterrupt, EOFError) as exc:
        print("Stopped: {}".format(exc or "interrupted"), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
