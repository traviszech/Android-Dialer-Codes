#!/usr/bin/env python3
"""Plan discovery reviews and run only independently approved OEM information tests."""
import argparse
import csv
import hashlib
import json
import os
import sys
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path

import compare_secretcodes as compare
import test_dialpad as dialpad

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ("code", "classification", "catalog_overlap", "packages", "evidence",
          "risk", "review_reason", "manufacturer", "model", "android_version",
          "build", "result", "observed_utc", "before_activity", "after_activity",
          "notes")


def now():
    return datetime.now(timezone.utc).isoformat()


def catalog_data(refresh):
    index = compare.load_known(ROOT / "KNOWN_CODES.txt", refresh)
    master = ROOT / "ANDROID_SECRET_CODES_MASTER_LIST.md"
    text = master.read_text(encoding="utf-8-sig") if master.is_file() else ""
    known = set(compare.ROW.findall(text)) | index
    if not known:
        raise ValueError("No known-code catalog is available.")
    return text, known


def plan(records, catalog, known, meta, retest=False):
    candidates, by_digits, exact, variants, new, held, scoped, legacy = compare.compare(
        catalog, records, known)
    rows = []
    manufacturer = meta.get("manufacturer", "").casefold()

    def row(code, classification, source, risk, reason, eligible):
        packages = candidates[source]
        evidence = set().union(*packages.values())
        return dict(code=code, classification=classification,
                    catalog_overlap="; ".join(sorted(by_digits.get(compare.numeric_key(source), ()))),
                    packages="; ".join(sorted(packages)),
                    evidence="; ".join(sorted(evidence)), risk=risk,
                    review_reason=reason, **meta, result="pending" if eligible else "unverified",
                    observed_utc="", before_activity="", after_activity="", notes="",
                    eligible=eligible, completed=False, attempts=0)

    for code in new + variants:
        package_map = candidates[code]
        evidence = set().union(*package_map.values())
        approved = dialpad.APPROVED.get(code)
        same_vendor = approved and (approved[1] is None or approved[1] == manufacturer)
        eligible = (code in new and code not in known and same_vendor
                    and "scheme-scoped" in evidence)
        if eligible:
            rows.append(row(code, "new_approved", code, "reviewed_information",
                            approved[0], True))
        else:
            reason = ("Possible numeric overlap; syntax is not interchangeable."
                      if code in variants else
                      "No independent exact-code information-only approval.")
            if "scheme-scoped" not in evidence:
                reason += " No scheme-scoped evidence."
            rows.append(row(code, "syntax_overlap" if code in variants else "new_candidate",
                            code, "unknown", reason, False))

    # Reference tests are explicitly opt-in, fixed exact spellings, and are
    # NOT claims that an extracted wrapped host triggers the same operation.
    if retest:
        for code, (meaning, vendor) in dialpad.APPROVED.items():
            if code not in known or (vendor and vendor != manufacturer):
                continue
            source = "*#*#" + compare.numeric_key(code) + "#*#*"
            if source not in candidates:
                continue
            if not any("scheme-scoped" in ev for ev in candidates[source].values()):
                continue
            rows.append(row(code, "known_reference", source, "reviewed_information",
                            meaning + "; independent reference test, not wrapper equivalence.", True))
    stats = dict(export_records=len(records), unique_candidates=len(candidates),
                 exact_known_skipped=len(exact), numeric_overlaps=len(variants),
                 new_candidates=len(new), held_records=held, scheme_scoped=scoped,
                 legacy_records=legacy, eligible=sum(bool(r["eligible"]) for r in rows))
    return rows, stats


def atomic_write(path, writer):
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", newline="",
                                         dir=path.parent, prefix=".verify-", delete=False) as stream:
            temporary = Path(stream.name)
            writer(stream)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
    finally:
        if temporary is not None and temporary.exists():
            temporary.unlink()


def save(directory, session):
    # JSON is authoritative; CSV reports can be regenerated on resume.
    atomic_write(directory / "session.json",
                 lambda stream: json.dump(session, stream, indent=2, ensure_ascii=False))
    for filename, rows in (
        ("findings.csv", session["rows"]),
        ("findings_working.csv", [r for r in session["rows"] if r["result"] == "working"]),
    ):
        def write_csv(stream):
            writer = csv.DictWriter(stream, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows({k: compare.csv_safe(r.get(k, "")) for k in FIELDS} for r in rows)
        atomic_write(directory / filename, write_csv)


def get_metadata(device):
    properties = {"manufacturer": "ro.product.manufacturer", "model": "ro.product.model",
                  "android_version": "ro.build.version.release", "build": "ro.build.display.id"}
    data = {key: device.shell("getprop", prop).strip() for key, prop in properties.items()}
    if not all(data.values()):
        raise RuntimeError("Could not obtain complete device/build metadata.")
    return data


def validate_device(export_meta, actual):
    for field in ("manufacturer", "model", "android_version"):
        if not export_meta.get(field):
            raise ValueError("Export lacks unambiguous " + field + "; re-extract from the target.")
    for field in export_meta:
        if export_meta.get(field) and export_meta[field].casefold() != actual[field].casefold():
            raise ValueError("Connected device metadata differs from export: " + field)


def eligible_now(row, current_eligible, manufacturer):
    code = row["code"]
    approval = dialpad.APPROVED.get(code)
    return (code in current_eligible and bool(approval)
            and (approval[1] is None or approval[1] == manufacturer.casefold()))


def continue_confirmed(value):
    """Enter or the legacy 'test' confirms an explicitly enabled test."""
    return value.strip().casefold() in ("", "test")


def observe(prompt):
    while True:
        answer = input(prompt).strip().casefold()
        if answer in ("y", "n", "u", "q"):
            return answer


def execute(args, directory, session, freshly_planned, meta):
    current_eligible = {r["code"] for r in freshly_planned if r["eligible"]}
    pending = [r for r in session["rows"] if r["eligible"] and not r["completed"]
               and r["code"] in current_eligible]
    if not pending:
        print("No pending independently approved tests. No ADB commands sent.")
        return
    device = dialpad.Device(args.serial)
    actual = get_metadata(device)
    validate_device(meta, actual)
    if session.get("tested_device") and session["tested_device"] != actual:
        raise ValueError("Resume requires the same device model, Android version and firmware.")
    package, user = device.oem_dialer(actual["manufacturer"])
    if not all(eligible_now(r, current_eligible, actual["manufacturer"]) for r in pending):
        raise ValueError("A pending code is no longer approved for the connected device.")
    print("Target: {} {} / Android {} / build {}; OEM dialer: {}".format(
        actual["manufacturer"], actual["model"], actual["android_version"], actual["build"], package))
    print("Only these reviewed exact commands will be entered: " + ", ".join(r["code"] for r in pending))
    print("End active calls, return the target to home, and clear any leftover keypad digits.")
    print("Keep the phone unlocked. No Call button will be pressed.")
    if not continue_confirmed(input("Press Enter to start, or q to cancel: ")):
        return
    session["tested_device"] = actual
    save(directory, session)
    for i, row in enumerate(pending, 1):
        if not eligible_now(row, current_eligible, actual["manufacturer"]):
            raise RuntimeError("Approval changed; no further taps sent.")
        row.update(result="in_progress", attempts=row["attempts"] + 1, **actual)
        save(directory, session)  # interruption leaves a clearly marked retry
        code = row["code"]
        print("[{}/{}] {} — {}".format(i, len(pending), code, dialpad.APPROVED[code][0]))
        device.check_default_role(user, package)
        device.shell("am", "start", "--user", user, "-a", "android.intent.action.DIAL", "-p", package)
        before, mapping = dialpad.wait_for_ready_dialpad(device, package, args.prepare_seconds)
        dialpad.enter_approved_code(device, code, mapping, package, before, not args.standard)
        time.sleep(1)
        after = device.foreground()
        row.update(before_activity=before, after_activity=after)
        save(directory, session)
        print("Observe the screen, dismiss any dialog, then return the phone to home.")
        answer = observe("y=working, n=no response, u=unsure, q=save and quit: ")
        if answer == "q":
            row.update(result="unverified", completed=False)
            save(directory, session)
            break
        row.update(result={"y": "working", "n": "no_response", "u": "unverified"}[answer],
                   observed_utc=now(), completed=True)
        save(directory, session)
        if args.notes and answer == "y":
            print("Optional general description only; do not enter identifiers or private values.")
            row["notes"] = input("Observed function (Enter to skip): ").strip()
            save(directory, session)
        print("Saved: " + row["result"])
        if answer != "y" and i < len(pending):
            if not continue_confirmed(input("Clear remaining digits, return home, then press Enter to continue (q to stop): ")):
                break


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("export", type=Path, help="SecretCodes CSV or JSON from the target")
    parser.add_argument("--output-dir", type=Path, default=Path.cwd(), help="Parent directory for a new timestamped session")
    parser.add_argument("--resume", type=Path, help="Resume an existing session directory with the same export")
    parser.add_argument("--refresh-known", action="store_true", help="Fetch current known-code index from GitHub")
    parser.add_argument("--execute", action="store_true", help="Enable only independently reviewed exact-code ADB testing")
    parser.add_argument("--retest-known", action="store_true", help="Opt in to fixed reviewed reference tests already cataloged")
    parser.add_argument("--serial", help="Select a connected authorized ADB device")
    parser.add_argument("--standard", action="store_true", help="Validate every digit prefix instead of fast mode")
    parser.add_argument("--prepare-seconds", type=int, choices=range(2, 61), default=12)
    parser.add_argument("--notes", action="store_true", help="Prompt for a general observation after a working test")
    args = parser.parse_args()
    directory = None
    try:
        digest = hashlib.sha256(args.export.read_bytes()).hexdigest()
        records = compare.read_export(args.export)
        meta = compare.export_metadata(args.export, records)
        catalog, known = catalog_data(args.refresh_known)
        if args.resume:
            directory = args.resume
            with (directory / "session.json").open(encoding="utf-8") as stream:
                session = json.load(stream)
            if session.get("version") != 1 or session.get("export_sha256") != digest:
                raise ValueError("Session does not match the supplied export.")
            retest = session["retest_known"]
            if args.retest_known and not retest:
                raise ValueError("Cannot change reference-test mode on resume; start a new session.")
        else:
            retest = args.retest_known
        rows, stats = plan(records, catalog, known, meta, retest)
        if args.resume:
            # Reconcile approval on every run. Preserve earlier observations.
            still_eligible = {r["code"] for r in rows if r["eligible"]}
            for row in session["rows"]:
                if row["eligible"] and row["code"] not in still_eligible and not row["completed"]:
                    row.update(eligible=False, result="unverified",
                               review_reason="No longer eligible under current catalog/approval.")
        else:
            args.output_dir.mkdir(parents=True, exist_ok=True)
            stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            directory = Path(tempfile.mkdtemp(prefix="SecretCodes_Verification_" + stamp + "_",
                                               dir=args.output_dir))
            session = dict(version=1, created_utc=now(), export_sha256=digest,
                           retest_known=retest, export_metadata=meta, stats=stats, rows=rows)
        save(directory, session)
        print("Session: " + str(directory))
        print("Known exact skipped: {exact_known_skipped}; possible syntax overlaps: {numeric_overlaps}; "
              "new candidates: {new_candidates}; held records: {held_records}; "
              "reviewed tests: {eligible}.".format(**stats))
        if args.execute:
            execute(args, directory, session, rows, meta)
        else:
            print("Plan only. No ADB commands sent. Use --execute to run eligible reviewed tests.")
        print("Report: " + str(directory / "findings.csv"))
        print("Working results: " + str(directory / "findings_working.csv"))
        return 0
    except (OSError, ValueError, RuntimeError, csv.Error, KeyError, TypeError,
            EOFError, KeyboardInterrupt) as exc:
        print("Stopped: {}".format(exc or "interrupted"), file=sys.stderr)
        if directory:
            print("Session directory: " + str(directory), file=sys.stderr)
        print("If any digits were entered, clear them manually before resuming.", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
