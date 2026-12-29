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
