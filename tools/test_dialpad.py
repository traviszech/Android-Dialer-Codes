#!/usr/bin/env python3
"""Opt-in ADB dialpad testing for fixed read-only information codes. Never calls or dials unknown codes."""
import argparse
import csv
import json
import os
import tempfile
import re
import subprocess
import sys
import time
import unicodedata
import uuid
import xml.etree.ElementTree as ET
from pathlib import Path

# Exact, read-only public information commands only. Do not populate this
# allowlist from an export, wrapper guesses, or an unreviewed catalog entry.
APPROVED = {
    "*#06#": ("IMEI display", None),
    "*#07#": ("Regulatory information", None),
    "*#1234#": ("Samsung firmware information", "samsung"),
    "*#9999#": ("Reported Samsung software-version information (not verified on this model)", "samsung"),
}
WORKFLOW = ("*#06#", "*#9999#")
OEM_DIALERS = {"samsung": "com.samsung.android.dialer",
               "motorola": "com.google.android.dialer"}
KEYS = "123456789*0#"
NAMES = {"0": "zero", "1": "one", "2": "two", "3": "three",
         "4": "four", "5": "five", "6": "six", "7": "seven",
         "8": "eight", "9": "nine", "*": "star", "#": "pound"}
ALPHABET = {"2": "abc", "3": "def", "4": "ghi", "5": "jkl",
            "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"}
COMPONENT = re.compile(r"([A-Za-z][A-Za-z0-9_.]*/[A-Za-z0-9_.$]+)")
BOUNDS = re.compile(r"\[(\d+),(\d+)\]\[(\d+),(\d+)\]\Z")


def run(args):
    try:
        p = subprocess.run(args, stdin=subprocess.DEVNULL, capture_output=True,
                           text=True, timeout=35, check=False)
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise RuntimeError("ADB command failed or timed out.") from exc
    if p.returncode:
        raise RuntimeError("ADB command failed: " + " ".join(args[-3:]))
    return p.stdout


class Device:
    def __init__(self, requested):
        lines = run(["adb", "devices"]).splitlines()
        online = [p[0] for line in lines if len(p := line.split()) >= 2 and p[1] == "device"]
        if requested:
            if requested not in online:
                raise RuntimeError("Requested device is not connected and authorized.")
            self.serial = requested
        elif len(online) == 1:
            self.serial = online[0]
        else:
            raise RuntimeError("Connect exactly one authorized device or specify --serial.")

    def shell(self, *args):
        return run(["adb", "-s", self.serial, "shell", *args])

    def oem_dialer(self, manufacturer):
        package = OEM_DIALERS.get(manufacturer.casefold())
        if package is None:
            raise RuntimeError("Factory dialer mapping not verified for this manufacturer; refusing to guess.")
        user = self.shell("am", "get-current-user").strip()
        if not re.fullmatch(r"[0-9]+", user):
            raise RuntimeError("Could not determine the active Android user.")
        system_packages = self.shell("pm", "list", "packages", "-s", "--user", user)
        if "package:" + package not in system_packages.splitlines():
            raise RuntimeError("Expected OEM dialer is not an installed system package: " + package)
        self.check_default_role(user, package)
        result = self.shell("cmd", "package", "resolve-activity", "--brief", "--user", user,
                            "-a", "android.intent.action.DIAL", "-p", package)
        matches = COMPONENT.findall(result)
        if not matches or matches[-1].split("/", 1)[0] != package:
            raise RuntimeError("OEM Phone app does not resolve an ACTION_DIAL activity.")
        return package, user

    def check_default_role(self, user, package):
        holders = self.shell("cmd", "role", "get-role-holders", "--user", user,
                             "android.app.role.DIALER")
        roles = [line.strip() for line in holders.splitlines() if line.strip()]
        if roles != [package]:
            raise RuntimeError("OEM dialer is not the default Phone app. Set " + package +
                               " as default in Settings > Apps > Default apps > Phone app, "
                               "then retry. No default role was changed.")

    def foreground(self):
        output = self.shell("dumpsys", "activity", "activities")
        for marker in ("topResumedActivity", "mResumedActivity", "ResumedActivity"):
            for line in output.splitlines():
                if marker in line:
                    match = COMPONENT.search(line)
                    if match:
                        return match.group(1)
        raise RuntimeError("Unable to identify the active activity; stopping.")

    def hierarchy(self):
        path = "/data/local/tmp/dialpad_test_" + uuid.uuid4().hex + ".xml"
        try:
            self.shell("uiautomator", "dump", path)
            return ET.fromstring(self.shell("cat", path))
        except ET.ParseError as exc:
            raise RuntimeError("Could not read the dialpad UI hierarchy.") from exc
        finally:
            self.shell("rm", "-f", path)


def center(node):
    match = BOUNDS.fullmatch(node.get("bounds", ""))
    if not match:
        return None
    x1, y1, x2, y2 = map(int, match.groups())
    if x2 <= x1 or y2 <= y1:
        return None
    return ((x1 + x2) // 2, (y1 + y2) // 2)


def label_matches(value, key):
    value = " ".join(value.casefold().split())
    aliases = {key, NAMES[key]}
    if key == "*":
        aliases |= {"asterisk"}
    elif key == "#":
        aliases |= {"hash", "number sign", "hash sign"}
    elif key == "0":
        aliases |= {"0+", "0 +", "0 plus", "zero plus"}
    elif key in ALPHABET:
        aliases |= {key + " " + ALPHABET[key], key + ", " + ALPHABET[key],
                    key + " " + " ".join(ALPHABET[key])}
    return value in aliases


def id_matches(value, key):
    name = value.rsplit("/", 1)[-1].casefold()
    alternatives = {NAMES[key]}
    if key in "0123456789":
        alternatives |= {key}
    elif key == "#":
        alternatives |= {"hash"}
    else:
        alternatives |= {"asterisk"}
    return name in {prefix + token for token in alternatives
                    for prefix in ("", "key_", "digit_", "dialpad_", "dialpad_key_", "button_")}


def keypad(root, package):
    parents = {child: parent for parent in root.iter() for child in parent}
    positions = {key: {} for key in KEYS}
    for node in root.iter("node"):
        if node.get("package") != package or node.get("enabled") != "true":
            continue
        if node.get("visible-to-user") == "false":
            continue
        target = node
        # A label may be a child of the actual clickable key.
        while target is not None and target.get("clickable") != "true":
            target = parents.get(target)
        if (target is None or target.get("package") != package
                or target.get("enabled") != "true"):
            continue
        point = center(target)
        if point is None:
            continue
        for key in KEYS:
            score = 0
            if id_matches(node.get("resource-id", ""), key):
                score = 2
            elif any(label_matches(node.get(attr, ""), key) for attr in ("text", "content-desc")):
                score = 1
            if score:
                positions[key][point] = max(positions[key].get(point, 0), score)
    result = {}
    for key in KEYS:
        points = positions[key]
        if not points:
            raise RuntimeError("Dialpad key not found: " + key)
        best = max(points.values())
        unique = [p for p, score in points.items() if score == best]
        if len(unique) != 1:
            raise RuntimeError("Ambiguous dialpad key: " + key)
        result[key] = unique[0]
    if len(set(result.values())) != 12:
        raise RuntimeError("Dialpad keys overlap; refusing to tap.")
    # Require a consistent four-row, three-column keypad layout; never guess
    # at coordinates on an unknown screen.
    rows = [[result[k] for k in KEYS[i:i+3]] for i in (0, 3, 6, 9)]
    if not all(row[0][0] < row[1][0] < row[2][0] for row in rows):
        raise RuntimeError("Unexpected keypad column order.")
    if not all(rows[i][j][1] < rows[i+1][j][1] for i in range(3) for j in range(3)):
        raise RuntimeError("Unexpected keypad row order.")
    return result


EMPTY_LABELS = {
    "enter phone number", "enter a phone number", "enter number", "enter a number",
    "phone number", "dial a number", "type a number", "number",
    "enter digits", "no digits entered", "no numbers entered", "dialpad",
    "dial pad", "dialpad input", "dial pad input",
}


def normalize_dialed_field(text, hint=""):
    """Accept only actual empty content, recognized empty labels, or literal digits."""
    def visible(value):
        # UIAutomator can expose bidi marks/zero-width format characters as text.
        # These are presentation-only; actual digits, stars and hashes are preserved.
        return "".join(ch for ch in value if unicodedata.category(ch) != "Cf")
    clean = visible(text).strip()
    if not clean:
        return ""
    compact = "".join(clean.split())
    if re.fullmatch(r"[0-9*#]+", compact):
        return compact

    phrase = " ".join(clean.casefold().split())
    hint_phrase = " ".join(visible(hint).casefold().split())
    # Never infer emptiness from arbitrary nonnumeric content. Only an explicit
    # matching hint or a known empty accessibility label is accepted as empty.
    if not any(ch.isdigit() or ch in "*#" for ch in clean):
        if phrase in EMPTY_LABELS or (hint_phrase and phrase == hint_phrase):
            return ""
    raise RuntimeError(
        "Unrecognized dialpad field content ({} visible character(s); "
        "explicit hint={}); stopped without treating it as empty.".format(
            len(clean), "present" if hint_phrase else "absent"
        )
    )


def dialed_digits(root, package):
    """Read only the editable dialpad field before tapping; never log its contents."""
    ids = {"digits", "dialpad_digits", "dialpad_input", "digits_edit_text",
           "dialpad_edit_text", "dialpad_number", "dialpad_digits_text",
           "phone_number", "input_digits"}
    matches = []
    for node in root.iter("node"):
        if node.get("package") != package or node.get("enabled") != "true":
            continue
        if node.get("visible-to-user") == "false":
            continue
        resource_id = node.get("resource-id", "").rsplit("/", 1)[-1].casefold()
        if resource_id in ids and "EditText" in node.get("class", ""):
            matches.append((node.get("text", ""), node.get("hint", "")))
    if len(matches) != 1:
        raise RuntimeError("Cannot identify a unique editable dialpad field; refusing to tap.")
    return normalize_dialed_field(*matches[0])


def csv_hosts(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if "secret_code" not in (reader.fieldnames or []):
            raise ValueError("CSV must contain a secret_code column.")
        return {r["secret_code"] for r in reader}


def eligible_codes(path):
    hosts = csv_hosts(path) if path else None
    # CSV contains numeric authority hosts, not the actual dialer spelling.
    # This is only a filter over fixed, independently reviewed exact codes.
    return [code for code in APPROVED
            if hosts is None or code.replace("*", "").replace("#", "") in hosts]


def enter_approved_code(device, code, original, package, before, fast=False):
    """Enter one fixed allowlisted code on an already-validated empty dialpad."""
    if code not in APPROVED:
        raise ValueError("Code is not approved for this test.")
    prefix = ""
    for index, digit in enumerate(code):
        # An activity change invalidates the originally verified keypad.
        if device.foreground() != before:
            raise RuntimeError("Dialer activity changed; stopped before remaining taps.")
        # Standard checks each prefix. Fast checks the initial digit and
        # the entire prefix before the final #, avoiding middle-digit dumps.
        # The initial empty field and keypad were validated by the caller.
        verify = index > 0 and (not fast or index == 1 or index == len(code) - 1)
        if verify:
            hierarchy = device.hierarchy()
            if keypad(hierarchy, package) != original:
                raise RuntimeError("Keypad layout changed; stopped before remaining taps.")
            if dialed_digits(hierarchy, package) != prefix:
                raise RuntimeError("Dialed prefix differs from the approved sequence; stopped.")
        x, y = original[digit]
        device.shell("input", "tap", str(x), str(y))
        prefix += digit
        if index < len(code) - 1:
            time.sleep(0.25)


def wait_for_ready_dialpad(device, package, max_wait):
    """Start as soon as the OEM dialpad is visibly ready and empty."""
    deadline = time.monotonic() + max_wait
    reason = "OEM dialer is not in the foreground."
    while True:
        try:
            activity = device.foreground()
            if activity.split("/", 1)[0] != package:
                raise RuntimeError("OEM default dialer is not in the foreground.")
            hierarchy = device.hierarchy()
            mapping = keypad(hierarchy, package)
            if dialed_digits(hierarchy, package) != "":
                raise RuntimeError("The keypad is not empty; clear it manually.")
            if device.foreground() != activity:
                raise RuntimeError("Dialer activity changed during preparation.")
            return activity, mapping
        except RuntimeError as exc:
            reason = str(exc)
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            raise RuntimeError("Dialpad was not ready before timeout: " + reason)
        time.sleep(min(0.25, remaining))


def confirmed(value):
    return value.strip().casefold() == "test"


def run_one_test(device, args, code, package, user, next_code=None):
    print("Test: {} ({}).".format(code, APPROVED[code][0]))
    device.check_default_role(user, package)
    device.shell("am", "start", "--user", user, "-a", "android.intent.action.DIAL", "-p", package)
    before, original = wait_for_ready_dialpad(device, package, args.prepare_seconds)
    print("Verified an empty dialpad and all twelve keypad positions. Entering one approved sequence...")
    enter_approved_code(device, code, original, package, before, args.fast)

    time.sleep(1)
    after = device.foreground()
    print("Activity before: " + before)
    print("Activity after:  " + after)
    print("No Call button was pressed, and no screenshot or result-screen UI dump was taken.")
    print("An unchanged activity may still contain a diagnostic dialog.")
    if next_code:
        print("After observing the result, dismiss any dialog and return the target to its home screen.")
        prompt = "Observed diagnostic screen? [y = run " + next_code + "; n/u = review before continuing]: "
    else:
        prompt = "Observed diagnostic screen? [y/n/u (unsure)]: "
    response = input(prompt).strip().casefold()
    observed = {"y": "triggered", "n": "not_triggered"}.get(response, "unknown")
    print("Observation: " + observed)
    return {"code": code, "mode": "fast" if args.fast else "standard",
            "before_activity": before, "after_activity": after, "observation": observed}


def save_results(path, results, workflow):
    """Keep a valid local JSON file after each completed step."""
    document = {"workflow": "samsung_information", "results": results} if workflow else results[0]
    if len(results) == 1:
        with path.open("x", encoding="utf-8") as stream:
            json.dump(document, stream, indent=2)
            stream.write("\n")
        return
    temp = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent,
                                         prefix=".dialpad-report-", delete=False) as stream:
            temp = Path(stream.name)
            json.dump(document, stream, indent=2)
            stream.write("\n")
        os.replace(temp, path)
    finally:
        if temp is not None and temp.exists():
            temp.unlink()


def run_workflow(device, args, codes, package, user):
    results = []
    for index, code in enumerate(codes):
        next_code = codes[index + 1] if index + 1 < len(codes) else None
        result = run_one_test(device, args, code, package, user, next_code)
        results.append(result)
        if args.report:
            save_results(args.report, results, args.workflow)
            print("Result saved locally: " + str(args.report))
        if next_code and result["observation"] != "triggered":
            print("Code did not trigger or result is uncertain. Clear any remaining digits and return home.")
            if not confirmed(input("Type test to continue with " + next_code + ", or anything else to stop: ")):
                print("Workflow stopped. No further codes entered.")
                break
    return results


def execute(args):
    device = Device(args.serial)
    codes = WORKFLOW if args.workflow else (args.code,)
    actual_manufacturer = device.shell("getprop", "ro.product.manufacturer").strip()
    model = device.shell("getprop", "ro.product.model").strip()
    package, user = device.oem_dialer(actual_manufacturer)
    for code in codes:
        manufacturer = APPROVED[code][1]
        if manufacturer and actual_manufacturer.casefold() != manufacturer:
            raise RuntimeError("This approved code or workflow is restricted to Samsung devices.")
    print("Target device: {} {}. Dialer: {}.".format(actual_manufacturer, model, package))
    print("Planned sequence: " + " -> ".join(codes))
    print("Mode: {}.".format("fast" if args.fast else "standard"))
    if args.fast:
        print("Fast mode checks the first digit and the full prefix before the final key; middle taps reuse the initial keypad coordinates. Keep the screen untouched.")
    print("End any active call before starting. The test opens the dialer.")
    print("After each launch, the test waits up to {} seconds for a visible, empty keypad and starts as soon as it is ready.".format(args.prepare_seconds))
    print("Then keep the phone unlocked and do not interact during automated taps.")
    if not confirmed(input("Type test to open the dialer and start the controlled test: ")):
        print("Cancelled. No keypad taps sent.")
        return 0
    results = run_workflow(device, args, codes, package, user)
    print("Completed {} of {} planned test(s).".format(len(results), len(codes)))
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, help="Only offer approved codes whose digits occur in this CSV.")
    selection = parser.add_mutually_exclusive_group()
    selection.add_argument("--code", choices=APPROVED, default="*#06#", help="One exact approved code")
    selection.add_argument("--workflow", action="store_true", help="Fixed Samsung flow: *#06# then *#9999#.")
    parser.add_argument("--serial", help="ADB target serial or connected wireless endpoint")
    parser.add_argument("--execute", action="store_true", help="Enable selected test or fixed workflow, with interactive confirmation.")
    parser.add_argument("--fast", action="store_true", help="Skip middle-digit UI dumps; validate first digit and pre-final prefix.")
    parser.add_argument("--prepare-seconds", type=int, choices=range(2, 61), default=12,
                        metavar="2-60", help="Maximum readiness polling window (default 12 seconds; starts when empty).")
    parser.add_argument("--report", type=Path, help="Optional new local JSON result file (no identifiers).")
    args = parser.parse_args()
    try:
        eligible = eligible_codes(args.csv)
        if not args.execute:
            print("Plan only; no ADB commands or keypad taps were sent.")
            print("Eligible exact commands:")
            for code in eligible:
                print("  {} - {}".format(code, APPROVED[code][0]))
            print("Use --execute --code 'CODE' for a single interactive test, or --execute --workflow for the fixed Samsung flow.")
            return 0
        codes = WORKFLOW if args.workflow else (args.code,)
        if not all(code in eligible for code in codes):
            raise ValueError("One or more selected codes were not in the CSV-filtered approved list.")
        if args.report and args.report.exists():
            raise ValueError("Report already exists; choose a different filename.")
        return execute(args)
    except (OSError, ValueError, RuntimeError, csv.Error, EOFError, KeyboardInterrupt) as exc:
        print("Stopped: {}".format(exc), file=sys.stderr)
        print("If digits were entered, clear the dialpad manually.", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
