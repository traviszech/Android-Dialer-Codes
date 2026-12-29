#!/usr/bin/env python3
"""Read-only, local APK receiver analysis; never executes a candidate."""
import argparse
import csv
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

import compare_secretcodes as compare
import test_dialpad as dialpad
import verify_secretcodes as verify
from research_secretcodes import ACTIONS, COMPONENT

NS = "{http://schemas.android.com/apk/res/android}"
META = ("manufacturer", "model", "android_version", "build")
PACKAGE = re.compile(r"[A-Za-z][A-Za-z0-9_]*(?:\.[A-Za-z0-9_]+)+\Z")
CODE = re.compile(r"\*#\*#([0-9]{1,14})#\*#\*\Z")
APK_PATH = re.compile(r"/[A-Za-z0-9_./+=@~-]+\.apk\Z")
ACTION_COLUMNS = dict(zip(ACTIONS, ("modern_receivers", "legacy_receivers", "samsung_receivers")))
FIELDS = ("code", "package", "receiver", "resolved_action", "manifest_evidence",
          "source_evidence", "source_file", "literal_lines", "on_receive_lines",
          "analysis_status", *META)


def read_candidates(path, package, codes):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        required = {"code", "reported_package", "receiver_status", *META}
        if not required.issubset(reader.fieldnames or ()):
            raise ValueError("Expected receiver_research.csv with device/build metadata.")
        rows = [r for r in reader if r["reported_package"] == package
                and r["receiver_status"] == "matching_receiver"
                and (not codes or r["code"] in codes)]
    if not rows:
        raise ValueError("No matching candidates for this package/code selection.")
    for row in rows:
        if not CODE.fullmatch(row["code"]) or not all(row.get(k) for k in META):
            raise ValueError("Malformed candidate or missing firmware metadata.")
    metadata = {k: rows[0][k] for k in META}
    if any(any(row[k] != metadata[k] for k in META) for row in rows):
        raise ValueError("Selected rows contain mixed device metadata.")
    if codes - {r["code"] for r in rows}:
        raise ValueError("One or more requested codes are not matched in this package.")
    items = set()
    for row in rows:
        for action, column in ACTION_COLUMNS.items():
            for component in (row.get(column) or "").split(";"):
                component = component.strip()
                if not component:
                    continue
                if not COMPONENT.fullmatch(component) or component.split("/")[0] != package:
                    raise ValueError("Invalid reported receiver component.")
                items.add((row["code"], component, action))
    if not items:
        raise ValueError("No receiver components in selected report rows.")
    return sorted(items), metadata


def qualified(package, name):
    if name.startswith("."):
        return package + name
    return name if "." in name else package + "." + name


def manifest_evidence(manifests, package, receiver, action, host):
    """Associate the scheme, host, and action only within the same filter."""
    wanted = qualified(package, receiver.split("/", 1)[1])
    found, readable = set(), False
    for path in manifests:
        try:
            root = ET.parse(path).getroot()
        except (OSError, ET.ParseError):
            continue
        if root.get("package") != package:
            continue
        readable = True
        for node in root.findall("./application/receiver"):
            if qualified(package, node.get(NS + "name", "")) != wanted:
                continue
            for filt in node.findall("intent-filter"):
                if action not in {a.get(NS + "name") for a in filt.findall("action")}:
                    continue
                data = filt.findall("data")
                if "android_secret_code" not in {d.get(NS + "scheme") for d in data}:
                    continue
                hosts = {d.get(NS + "host") for d in data if d.get(NS + "host")}
                if host in hosts:
                    found.add("literal_host")
                elif not hosts:
                    found.add("scheme_without_host")
                elif any("*" in value or value.startswith("@") for value in hosts):
                    found.add("pattern_or_resource_host")
    if found:
        return "; ".join(sorted(found))
    return "no_matching_filter_in_decoded_manifest" if readable else "manifest_unavailable"


def inspect_source(roots, package, receiver, host):
    """Only report literal locations in the receiver class, not inferred behavior."""
    name = qualified(package, receiver.split("/", 1)[1]).split("$", 1)[0]
    relative = Path(*name.split(".")).with_suffix(".java")
    hits, entries, files = [], [], []
    literal = re.compile(r'"' + re.escape(host) + r'"')
    on_receive = re.compile(r"\bonReceive\s*\(")
    for root in roots:
        path = root / "sources" / relative
        if not path.is_file():
            continue
        label = root.name + "/sources/" + relative.as_posix()
        files.append(label)
        for i, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            if literal.search(line):
                hits.append(f"{root.name}:{i}")
            if on_receive.search(line):
                entries.append(f"{root.name}:{i}")
    status = ("receiver_class_literal_lead" if hits else
              "receiver_class_found_no_exact_string_literal" if files else "receiver_source_unavailable")
    return status, "; ".join(files), "; ".join(hits), "; ".join(entries)


def run(args, timeout):
    return subprocess.run(args, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                          stderr=subprocess.STDOUT, text=True, errors="replace",
                          timeout=timeout, check=False)


def obtain_apks(device, package, work):
    paths = []
    for line in device.shell("pm", "path", package).splitlines():
        if not line.startswith("package:") or not APK_PATH.fullmatch(line[8:]):
            raise RuntimeError("Unexpected APK path response; stopped.")
        paths.append(line[8:])
    if not paths:
        raise RuntimeError("No accessible APK paths for this package.")
    apks = []
    for i, remote in enumerate(dict.fromkeys(paths)):
        local = work / f"apk_{i:02d}.apk"
        result = run(["adb", "-s", device.serial, "pull", remote, str(local)], 180)
        if result.returncode or not local.is_file():
            raise RuntimeError("ADB could not copy an APK using ordinary permissions.")
        apks.append(local)
    return apks


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def analyze(args):
    if not PACKAGE.fullmatch(args.package):
        raise ValueError("Invalid package name.")
    wanted = set(args.code or ())
    if any(not CODE.fullmatch(code) for code in wanted):
        raise ValueError("Use the exact wrapped candidate from the research CSV.")
    items, meta = read_candidates(args.report, args.package, wanted)
    jadx = shutil.which(args.jadx)
    if not jadx:
        raise RuntimeError("JADX not found. Install it or supply --jadx /path/to/bin/jadx.")
    device = dialpad.Device(args.serial)
    verify.validate_device(meta, verify.get_metadata(device))
    args.output_dir.mkdir(parents=True, exist_ok=True)
    report_dir = Path(tempfile.mkdtemp(prefix="SecretCodes_APK_Analysis_", dir=args.output_dir))
    # Private working directory: APK binaries and decompiled sources are not report artifacts.
    with tempfile.TemporaryDirectory(prefix="secretcodes-apk-") as temp:
        work = Path(temp)
        apks = obtain_apks(device, args.package, work)
        roots, provenance = [], []
        for apk in apks:
            target = work / apk.stem
            print(f"Inspecting {apk.name} locally with JADX...", flush=True)
            result = run([jadx, "-d", str(target), "-j", str(args.threads), str(apk)], args.timeout)
            roots.append(target)
            provenance.append({"apk": apk.name, "sha256": digest(apk), "jadx_exit": result.returncode})
        verify.validate_device(meta, verify.get_metadata(device))
        manifests = [root / "resources" / "AndroidManifest.xml" for root in roots]
        rows = []
        for code, receiver, action in items:
            host = CODE.fullmatch(code).group(1)
            evidence = manifest_evidence(manifests, args.package, receiver, action, host)
            source, file, literal, on_receive = inspect_source(roots, args.package, receiver, host)
            rows.append(dict(code=code, package=args.package, receiver=receiver, resolved_action=action,
                             manifest_evidence=evidence, source_evidence=source, source_file=file,
                             literal_lines=literal, on_receive_lines=on_receive,
                             analysis_status="partial_decompilation" if any(p["jadx_exit"] for p in provenance)
                             else "static_leads_only", **meta))
        if args.keep_local:
            private = Path(tempfile.mkdtemp(prefix="SecretCodes_Private_", dir=Path.home()))
            private.chmod(0o700)
            for root in roots:
                if root.exists():
                    shutil.copytree(root, private / root.name)
            print("Local decompiled source (do not upload): " + str(private))
    def writer(stream):
        out = csv.DictWriter(stream, fieldnames=FIELDS)
        out.writeheader()
        out.writerows({k: compare.csv_safe(row[k]) for k in FIELDS} for row in rows)
    verify.atomic_write(report_dir / "handler_evidence.csv", writer)
    verify.atomic_write(report_dir / "provenance.json", lambda f: json.dump({
        "device": meta, "package": args.package, "research_csv_sha256": digest(args.report),
        "apks": provenance, "observed_utc": verify.now(),
        "limitations": "Static leads only; literal matches may be unrelated; missing matches do not prove absence. No code executed or function verified."
    }, f, indent=2))
    print(f"Report: {report_dir / 'handler_evidence.csv'}")
    print(f"{len(rows)} receiver/action records; no dialer launches, broadcasts, or settings changes.")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path, help="receiver_research.csv")
    parser.add_argument("--package", required=True, help="Exact reported package to inspect")
    parser.add_argument("--code", action="append", help="Limit to exact wrapped candidate; repeatable")
    parser.add_argument("--serial")
    parser.add_argument("--jadx", default="jadx")
    parser.add_argument("--output-dir", type=Path, default=Path.cwd())
    parser.add_argument("--keep-local", action="store_true", help="Keep decoded sources privately in HOME")
    parser.add_argument("--threads", type=int, default=2)
    parser.add_argument("--timeout", type=int, default=900, help="JADX timeout per APK in seconds")
    args = parser.parse_args()
    if not 1 <= args.threads <= 8 or args.timeout <= 0:
        parser.error("Threads must be 1–8; timeout must be positive.")
    try:
        return analyze(args)
    except (OSError, ValueError, RuntimeError, subprocess.TimeoutExpired, csv.Error, KeyboardInterrupt) as exc:
        print("Stopped: " + (str(exc) if not isinstance(exc, subprocess.TimeoutExpired)
                              else "Local analysis timed out."), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
