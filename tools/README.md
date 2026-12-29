# Discover and contribute dialer codes

[← Catalog home](../README.md) · [Master list](../ANDROID_SECRET_CODES_MASTER_LIST.md) · [Contribution guide](../CONTRIBUTING.md)

## SecretCodes — companion extraction tool

**Original developer:** [Douglas Fresh Habian / Fresh Forensics, LLC](https://github.com/DouglasFreshHabian/SecretCodes).  
**Companion fork:** [traviszech/SecretCodes](https://github.com/traviszech/SecretCodes), with wireless ADB support and a Windows batch edition.  
**Pinned version:** [`fbf1d00`](https://github.com/traviszech/SecretCodes/commit/fbf1d005ab9930c0430edc9acf7862edc4c09806).

Thank you, Douglas, for creating SecretCodes and making it available to the Android research community. It provides a useful way for device owners and authorized technicians to discover candidates for the master catalog.

The extractor is referenced as a separate Git submodule, not copied into the CC BY 4.0 catalog. No separate software license was found in the fork or upstream repository. The original project's rights and attribution remain separate.

> [!IMPORTANT]
> SecretCodes explores package-manager dumps from preinstalled/system apps on an authorized connected Android device, without root. The updated Bash extractor scopes authorities to the `android_secret_code` scheme within the same intent-filter block and labels CSV/JSON records with that scheme. Older Bash and current Windows exports still have the legacy filter and may include unrelated authorities. Scheme registration is evidence of a candidate, not functionality. They also cannot discover every OEM proprietary dialer handler or carrier MMI/USSD code. Treat all output as candidates for review, not as working codes or safe commands. The tool does not dial codes.

## 1. Get the extractor

Clone the catalog and initialize its optional companion submodule:

```bash
git clone --recurse-submodules https://github.com/traviszech/Android-Dialer-Codes.git
cd Android-Dialer-Codes
```

If you already cloned the catalog:

```bash
git pull
git submodule update --init tools/SecretCodes
```

Alternatively, visit the [companion fork](https://github.com/traviszech/SecretCodes) and obtain the scripts using its documented download or clone workflow.

Install [Android SDK Platform-Tools](https://developer.android.com/tools/releases/platform-tools) and add the directory containing ADB to your PATH. Enable USB debugging on a device you own or are authorized to examine, connect it, approve the on-device authorization prompt, and check that `adb devices` shows an authorized device. Do not share this command's output publicly; it can contain the device serial or wireless endpoint.

## 2. Extract candidates

Run these commands from the root of your **Android-Dialer-Codes** checkout.

### Linux / Bash (USB or wireless)

```bash
bash tools/SecretCodes/secretCodes.sh --csv
bash tools/SecretCodes/secretCodes.sh -wireless --csv
# Termux: after granting shared storage access
bash tools/SecretCodes/secretCodes.sh -wireless --csv --output-dir ~/storage/downloads
```

### Windows Command Prompt (USB or wireless)

```bat
tools\SecretCodes\secretCodes.bat --csv
tools\SecretCodes\secretCodes.bat -wireless --csv
```

For Windows PowerShell, prefix the script path with a dot and backslash (`.\`). The Windows edition uses built-in PowerShell 5.1. Both versions accept `--json` instead of `--csv`, `--quiet`, and `--help`.

For wireless debugging, complete the phone's ADB pairing first; the script can connect to a specified debugging endpoint using `-wireless HOST:PORT` after pairing. Use the pairing and connection instructions in the [SecretCodes README](https://github.com/traviszech/SecretCodes#-wireless-adb). Pairing and connection ports are different. Disconnect ADB and disable debugging when finished.

Both extractors create timestamped `Secret_Codes_*.csv` or `.json` in your current working directory by default. Bash supports `--output-dir DIR`, verifies completed writes and reports the absolute path unless quiet mode is selected. Bash reports the number of system packages scanned and package/code records exported (unless quiet mode is selected), returns exit code 2 for a partial export, and reports package dump failures. An empty system-package list is treated as an error. Keep raw exports local.

## 3. Compare against the catalog (optional, Python 3)

The original, offline [comparison helper](compare_secretcodes.py) accepts CSV or JSON output from both versions of the extractor. It groups numeric candidates by their reporting packages and evidence, then separates exact catalog matches, possible syntax variants/numeric overlaps, and genuinely new numeric candidates. Numeric comparison preserves leading zeros, compares punctuation-stripped literal sequences (even when internal separators differ), and does not expand placeholder templates. A numeric overlap does not establish equivalence. It distinguishes Bash scheme-scoped records from legacy/unscoped exports and produces a local Markdown report. It never connects to the phone, dials codes, changes the catalog or uploads data. It does not print the export's device metadata.

Replace the example filename with your actual timestamped export:

```bash
python3 tools/compare_secretcodes.py Secret_Codes_2026-12-29_12-00-00.csv > secretcodes-candidates.md
```

On Windows, use `py -3` instead of `python3` if applicable.

The helper counts and holds non-numeric, unusually long (15+ digit), or malformed records without printing them; the input export remains unchanged for manual investigation. Leading zeros are retained. It does not assume a different wrapper, such as a Samsung keystring, is equivalent. Legacy/unscoped numeric candidates may be unrelated authorities; all candidates could contain sensitive values. Inspect locally and confirm the actual registered scheme before sharing any rows.

## 4. Contribute reviewed findings

1. Open the [master list](../ANDROID_SECRET_CODES_MASTER_LIST.md) and search for the exact syntax. A candidate not already present is not automatically a valid code.
2. For each reviewed candidate, identify the device model, Android/firmware build and package, and cite evidence that the host is registered for `android_secret_code`. If only an authority string was observed, say so.
3. Do not dial unknown commands merely to confirm them. If already independently tested and safe, describe the observed result. Registration-only findings must remain distinct from functional verification.
4. Review your report manually and remove any personal identifiers, device serials, phone numbers, IP addresses, account data, credentials, and private logs.
5. [Submit a code report](https://github.com/traviszech/Android-Dialer-Codes/issues/new?template=code-report.md) with the reviewed findings, or [follow the contribution guide](../CONTRIBUTING.md). Existing entries can receive additional compatibility evidence instead of duplicate rows.

**Nothing is uploaded automatically.** Do not attach unreviewed exports, APKs, screenshots or raw package dumps. The catalog maintainer reviews the candidate, evidence, risk and duplication before inclusion.

## 5. Controlled dialpad testing (experimental)

The optional [test utility](test_dialpad.py) tests an explicitly approved read-only information command, or a fixed two-code Samsung workflow, through ADB touchscreen keypad taps. It does not use a prefilled dialer URI or a call intent, does not press Call, and does not broadcast secret-code actions. It does not batch-execute arbitrary CSV discoveries.

Initial exact commands are `*#06#` (IMEI display), `*#07#` (regulatory information) and `*#1234#` (Samsung-only firmware information), as well as `*#9999#` (reported Samsung software-version display, not verified on this model). Availability and keypad accessibility vary by model, dialer and firmware. The utility accepts only the mapped system dialer that holds the current Android user's default Phone role: Samsung Phone on Samsung, and system-installed Google Phone on Motorola. Other OEMs are not assumed supported. Set the OEM app as default manually (Settings > Apps > Default apps > Phone app) if necessary. The tool never changes roles or falls back to another dialer. Do not broaden this fixed allowlist based on a CSV.

Install Python 3 and connect an authorized ADB device. To test the phone running Termux itself, first pair/connect to that phone using Wireless debugging (not a different Android target). Review the local target list with `adb devices`. If more than one device is connected, specify the intended endpoint with `--serial`; the tool prints the manufacturer/model before confirmation.

Dry run (no ADB or taps):

```bash
python tools/test_dialpad.py
```

Optionally filter the approved list against a local CSV's numeric hosts; this does not establish syntax equivalence:

```bash
python tools/test_dialpad.py --csv path/to/Secret_Codes.csv
```

To test the IMEI information screen on one authorized phone:

```bash
python tools/test_dialpad.py --execute --code '*#06#' --prepare-seconds 15
```

Type `test` when ready (case-insensitive). After launch, open the keypad and clear existing digits if needed. The tester begins as soon as the empty OEM keypad passes verification, rather than sleeping for the whole `--prepare-seconds` polling window. If the previous code cleared itself automatically, no manual erasure or fixed delay is required. The script requires an idle dialer with an accessible, empty digit field and all twelve unambiguous keypad keys. In standard mode it checks the foreground activity, key layout and entered prefix before each tap; an unfamiliar layout causes it to stop rather than guess. The original empty keypad is checked before the first tap. Stay on that screen until the sequence is completed. The program reads the foreground activity afterward, not the result-screen hierarchy or a screenshot. An unchanged activity may still show a dialog. Observe the result yourself, then return to Termux to answer the prompt. Do not share IMEI information.

### Optional fast mode

```bash
python tools/test_dialpad.py --execute --code '*#06#' --fast
```

Fast mode keeps the 250 ms intentional pause between taps, confirms the first entered digit and the full prefix immediately before the final key, and checks the foreground activity before every tap. It skips UI hierarchy dumps for intermediate digits and reuses the verified coordinates there. Actual intervals include ADB overhead; fast mode has less intermediate verification than standard mode. It remains restricted to the same allowlisted codes, OEM role checks, and interactive approval. Do not touch or rotate the device during testing. Standard mode remains the default.

### Fixed Samsung two-code workflow

```bash
python tools/test_dialpad.py --execute --workflow --fast
```

The workflow tests `*#06#` followed by `*#9999#`, both using the original Samsung Phone app. The latter is reported as a software-version screen on some Samsung firmware, not independently verified on this model. After observing the first result, dismiss any result dialog and return to the home screen. Answer `y` to advance directly; if the dialer cleared the code automatically, no manual clearing confirmation is needed. Answer `n` or `u` to review an unsuccessful/uncertain result, manually clear any leftover digits, and type `test` to continue or anything else to stop. Every new run still checks the OEM role, keypad and empty field before entering a code. No unknown codes are generated from the CSV.

Optional `--report dialpad-test.json` writes a new local JSON file with the exact approved code, before/after activity names and user-reported outcome; in workflow mode it preserves the completed results after each step. It excludes serials, IMEIs and result screen contents. No automatic uploads occur. Temporary pre-tap UI hierarchy dumps are removed from the device; never test while displaying unrelated private content.

Standard mode was successfully tested by the maintainer with the `*#06#` information code on a Samsung Galaxy S21 Ultra (SM-G998U, Android 15), with Samsung Phone selected as default, via wireless ADB from another Android device. The maintainer also reported that fast mode improved speed on the S21. Individual readiness-check timing still needs physical retesting.

## Known-code index and device observation CSVs

[KNOWN_CODES.txt](../KNOWN_CODES.txt) is the machine-readable index of all 212 catalog strings as of 2026-12-29 (one exact spelling per line, including templates). It is downloaded with the repository. Keep it synchronized with the master Markdown file when adding or removing catalog entries. The comparator also checks the local Markdown catalog when present, so recent local additions are included even if the index has not been regenerated.

To compare an export with the latest published index and write a deduplicated local review queue:

```bash
python tools/compare_secretcodes.py ~/storage/downloads/Secret_Codes_YYYY-MM-DD_HH-MM-SS.csv \
  --refresh-known --review-csv findings.csv
```

- Exact catalog matches are excluded from the review CSV. Numeric overlap rows are retained with a separate classification, not treated as equivalent commands.
- Manufacturer, model, Android version and build are copied when available in the export. Use the corresponding command-line options to supply missing values. Serial numbers and ADB endpoints are not copied.
- `--refresh-known` fetches the current published index over HTTPS; omit it to use the cloned index offline. If neither the index nor the Markdown catalog is available, comparison stops.
- To record **previously observed, independently reviewed results**, add `--record-results` to the command. Use y (working), n (no observed response), u (unverified), or q (save and quit). The second file, `findings_working.csv`, contains only entries marked working. Use fresh filenames for each run; existing CSVs are not overwritten.
- The comparison tool does not send dialer intents, tap keys, or otherwise execute CSV candidates. The separate controlled dialpad tool remains restricted to reviewed information-only codes. Never assume an unknown registered code is safe.

Maintainer observation: on the Galaxy S21 Ultra SM-G998U running Android 15, the OEM Samsung Phone dialer successfully displayed software-version information using the `*#9999#` supervised information workflow on 2026-12-29. Google Phone did not trigger the same OEM behavior.

## Resumable verification sessions

The new `verify_secretcodes.py` coordinates the comparison and the fixed read-only ADB tester without modifying either original tool. It defaults to discovery planning, excludes exact known codes from the candidate queue, retains numeric overlaps, and marks unreviewed candidates as unverified. With the current allowlist all approved reference codes are already cataloged, so the default discovery queue has no automatically executable unknown codes.

```bash
python tools/verify_secretcodes.py ~/storage/downloads/Secret_Codes_YYYY-MM-DD_HH-MM-SS.csv \
  --refresh-known --output-dir ~/storage/downloads
```

To exercise the reviewed ADB workflow on an authorized target with the stock OEM dialer selected, explicitly opt in to cataloged reference tests:

```bash
python tools/verify_secretcodes.py ~/storage/downloads/Secret_Codes_YYYY-MM-DD_HH-MM-SS.csv \
  --refresh-known --output-dir ~/storage/downloads --retest-known --execute
```

Reference tests use the exact fixed approved spelling only; an extracted numeric host is a filter, not proof of wrapper equivalence. Only scheme-scoped records can qualify, manufacturer restrictions apply, and the target manufacturer, model and Android version must match the export. The verifier obtains the firmware build directly through ADB, never changes the default dialer, never presses Call, and does not collect result-screen data or device serial numbers. Press Enter to start (`q` cancels; `test` still works). Fast mode retains the 250 ms delay and existing prefix/foreground checks; `--standard` checks every digit. Use `y`, `n`, `u`, or `q`; after `n/u`, clear the keypad and press Enter to continue (`q` stops). After `y` no extra manual clearing prompt is added, but an empty keypad is still verified before every entry. Add `--notes` for an optional generic observation after a working test.

Each new session has a unique timestamped folder containing `session.json`, `findings.csv`, and `findings_working.csv`. Results are saved atomically after each test; an interrupted attempt remains marked in progress. To resume, supply the original export and the session directory printed by the program:

```bash
python tools/verify_secretcodes.py ~/storage/downloads/Secret_Codes_YYYY-MM-DD_HH-MM-SS.csv \
  --resume ~/storage/downloads/SecretCodes_Verification_EXAMPLE --execute --refresh-known
```

The resume operation verifies the original export digest and rechecks current eligibility. A completed observation is not repeated; use the same target device/firmware. Clear any leftover digits before resuming an interrupted test. The working CSV contains only user-observed working results; unknown candidates remain in the full review CSV. Review the files locally before submitting anything to GitHub. The program never uploads them. Seven offline tests, including mocked ADB execution and resume, passed; real-device validation of this new orchestrator remains pending.

## Read-only receiver research for uncataloged candidates

`research_secretcodes.py` classifies the new numeric candidates in an existing CSV/JSON export. It also annotates them with the 24 initial research leads in [candidate_evidence.json](research/candidate_evidence.json), distinguishing reports about other wrappers or devices from established behavior. The package-name hints are not verified functions. No new execution approvals are derived from these data.

Run against your authorized connected test device:

```bash
python tools/research_secretcodes.py ~/storage/downloads/Secret_Codes_YYYY-MM-DD_HH-MM-SS.csv \
  --refresh-known --output-dir ~/storage/downloads --check-receivers
```

The tool checks the current device model and Android version against the export, then queries the Android package manager for receivers that can resolve modern and legacy secret-code actions, plus the proprietary Samsung action on Samsung devices. The maintainer confirmed this action in the factory keystring package on SM-G998U (Android 15). The separate `samsung_receivers` CSV column distinguishes OEM matches from Android receiver matches. It does **not** dispatch the broadcast, launch a dialer, press keys, or change device settings. The resulting timestamped `SecretCodes_Research_*` folder contains `receiver_research.csv`, updated after each candidate. `matching_receiver` means a component in the reported package was resolved; a wildcard receiver can match, so this does not prove exact manifest host registration or functionality. `not_resolved` is not proof of absence, since shell visibility varies. `query_error` is kept separate from a negative result. Add `--include-overlaps` to research possible syntax variants too; exact known codes remain excluded. Omit `--check-receivers` for an offline research report.

References: [Android ACTION_SECRET_CODE documentation](https://developer.android.com/reference/android/telephony/TelephonyManager#ACTION_SECRET_CODE), [AOSP package-manager query implementation](https://android.googlesource.com/platform/frameworks/base/+/dbb4bc8012362e32eefbf62ef878ec9400d0b773/services/core/java/com/android/server/pm/PackageManagerShellCommand.java). Six offline research tests passed, including Samsung-specific resolution and non-Samsung behavior. On 2026-12-29 the maintainer completed the original two-action physical-device scan (128 candidates, 12 matched, 116 not resolved, no query errors). The expanded three-action query was subsequently validated on the same Galaxy S21 Ultra (SM-G998U, Android 15): 124 of 128 candidates resolved to matching packages, with four unresolved and no query errors. See the [device observation report](research/observations/SM-G998U_Android15_G998USQSJHZB1_2026-12-29.md) and [original receiver research CSV](research/observations/SM-G998U_Android15_G998USQSJHZB1_2026-12-29.csv) for firmware-specific evidence, receiver components, and research priorities. Research identifying possible state changes does not authorize functional tests. No unknown command was physically dialed.

## Local APK receiver analysis

The optional [analyze_receivers.py](analyze_receivers.py) tool takes the receiver research CSV and one explicitly chosen package. It uses ordinary, authorized ADB access to copy the installed APK(s) to a temporary local directory, validates the exact device/build against the report, then runs [JADX](https://github.com/skylot/jadx) locally. Install the JADX CLI and a compatible Java runtime first; `jadx --version` should work, or specify `--jadx /path/to/bin/jadx`. Use a desktop host if the phone cannot run the decompiler.

For the initial S21 Ultra version-receiver research:

```bash
python tools/analyze_receivers.py \
  ~/storage/downloads/SecretCodes_Research_YYYYMMDD_HHMMSS_EXAMPLE/receiver_research.csv \
  --package com.sec.android.app.factorykeystring \
  --code '*#*#0000#*#*' --code '*#*#278837#*#*' --code '*#*#4943#*#*' \
  --output-dir ~/storage/downloads
```

Omit the three code options to inspect all matching candidates in that single package. The timestamped report directory contains `handler_evidence.csv` (same-filter action/scheme/host evidence, receiver class locations, literal and onReceive line references) and `provenance.json` (device/build, APK hashes and JADX exit codes). Literal evidence may be unrelated to the actual handler; absent evidence is not proof of absence. Decompilation can fail or be incomplete. No APK or decoded source is included in the report. By default local APKs and decoded output are deleted after analysis; `--keep-local` keeps decoded sources in a private HOME directory for manual inspection. Do not upload proprietary APKs or decoded source. No code, broadcast, or settings action is executed, and no candidate is automatically approved for testing.

Five offline analyzer tests passed (including the saved S21 Ultra observation); nineteen total Python tests passed. Actual on-device APK pulling and JADX integration remain to be tested.
