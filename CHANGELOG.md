# Changelog

This changelog records notable changes to the Android Dialer Codes reference. Dates describe documentation revisions, not device-testing dates. Earlier versions remain available through Git history.

## Unreleased

- Recorded follow-up evidence for 15 reference URLs and updated the CCN guide link to the publisher's Spanish PDF route.

- Merged two citations pointing to the same PDF page. The catalog has 73 distinct reference URLs and 212 entries. Added checks for duplicate URLs and unresolved reference labels.

- Added offline checks for duplicate catalog entries, literal index consistency and published entry and reference counts.
- Added a GitHub Actions workflow for the Python 3.11 test suite on Windows and Linux. Documented the local command in the contributor guide.

## 2026-12-29 — Resumable discovery verification

- Added a separate verifier with timestamped session directories, known-code filtering, distinct syntax overlaps and local review/working CSVs.
- Reuses reviewed exact-code ADB entry with an explicit known-reference retest option, OEM and device metadata checks, 250 ms taps, interactive observations, and saved/resumable progress. Unreviewed candidates are never dialed.
- Seven offline regression tests passed, including simulated ADB and interrupted-session continuation. Hardware validation pending.

## 2026-12-29 — Controlled two-code Samsung workflow

- Added fixed `--workflow` mode: the previously tested `*#06#` followed by the reported read-only Samsung software-version code `*#9999#`. Both use the OEM-role checks and allowlist; no arbitrary CSV code execution.
- A positive user observation immediately advances to the next empty verified keypad. A negative or unsure result requests manual clearing and explicit continuation. Optional reports preserve completed results step by step.
- Five offline workflow tests passed for positive advancement, non-trigger/uncertain stop or continuation, and preserving prior results if a later test fails. Maintainer also reported successful dynamic readiness testing; the new workflow itself awaits a physical test.

## 2026-12-29 — Start as soon as the dialpad is ready

- Accept lowercase `test` (case-insensitive confirmation).
- Replace the unconditional preparation sleep with bounded readiness polling. Begin immediately once the OEM dialpad, all keys and blank input are verified; if previous successful entry cleared itself, no extra clearing delay is imposed.
- Nonempty or unrecognized fields still prevent taps. No automatic erasure or continuous code execution.
- Four offline readiness/confirmation tests passed. Maintainer reports fast mode improved speed on S21 Ultra; this change still needs hardware retesting.

## 2026-12-29 — Fast dialpad mode and physical verification

- Maintainer successfully triggered the approved IMEI information code on a Samsung Galaxy S21 Ultra (SM-G998U, Android 15) via individual ADB keypad taps using the stock Samsung Phone app as default. No IMEI values were collected.
- Added optional `--fast` mode with 250 ms pauses, first-digit and pre-final-prefix verification, and foreground activity checks. Middle-digit UI hierarchy dumps are skipped. Standard mode remains default, and the same fixed allowlist and interactive approval apply.
- Six offline regression tests passed for fast/standard check scheduling, incorrect prefix, activity changes and unknown-code rejection. Fast physical retest is pending.

## 2026-12-29 — OEM-only dialpad testing

- Samsung field test entered the approved sequence in Google Phone, which was selected as the default but was not the phone's original manufacturer dialer. Restrict testing to the mapped system OEM phone app (Samsung Phone on Samsung; system Google Phone on Motorola), check the actual active user's default Phone role and resolve/launch that exact package. No automatic role changes or fallback.
- Six offline tests passed for stock Samsung selection, rejecting Google Phone as Samsung's default, mapped Motorola system/default selection, missing system app, wrong activity and unsupported manufacturers. Physical retest is pending.

## 2026-12-29 — Dialpad empty-field compatibility

- A real Samsung S21 Ultra / Google Dialer test identified the keypad but rejected a visually empty field. Normalize invisible Unicode formatting and common exact empty-field placeholders, or explicit matching nonnumeric hint text, without accepting arbitrary nonnumeric text or dropping actual digits.
- Added five offline regression tests for blank fields, placeholders, literal prefixes, unknown content and XML handling. Physical retest is required to determine whether this resolves the device's actual field representation.

## 2026-12-29 — Controlled dialpad testing proof of concept

- Added an opt-in Python tool for testing one fixed, allowlisted read-only information code through ADB keypad taps rather than a prefilled dialer intent.
- Requires explicit confirmation, verifies the default dialer, empty digit field, twelve keys, unchanged layout and expected prefix; never presses Call or automatically executes CSV discoveries.
- Optional local result report captures foreground activities and the user's observed outcome, without recording identifiers or result-screen UI dumps.
- Simulated tests passed for dry run, CSV filtering, cancellation, tap sequence, nonempty keypad refusal and rejecting arbitrary codes. Actual Moto/Samsung layout and handler behavior are pending physical testing. The master catalog and extractor are unchanged.

## 2026-12-29 — ADB scan regression fix

- Maintainer's Galaxy S21 (Android 15) wireless test exposed a scan that stopped after the first package. Reproduced this with a mock ADB subprocess consuming stdin; isolated ADB stdin and added a regression test in the companion fork.
- Added system-package scan counts and an error when no valid package list is returned; advanced the companion submodule to [fbf1d00](https://github.com/traviszech/SecretCodes/commit/fbf1d005ab9930c0430edc9acf7862edc4c09806).
- Simulated regression test passes; physical retest is pending. Catalog and Python comparator are unchanged.

## 2026-12-29 — Termux field-test refinements

- After maintainer testing over wireless ADB and Termux, advanced the companion submodule to [683a5d7](https://github.com/traviszech/SecretCodes/commit/683a5d755d9d5578b5aa3af4b81af70201a26061).
- Bash now scopes literal authority fields to the secret-code scheme within intent-filter blocks, includes scheme evidence in structured output, accepts an explicit output directory and checks completed writes and failed package dumps.
- The Python comparator separates exact matches, possible syntax variants/numeric overlaps, and new numeric candidates, preserving leading zeros and retaining backward compatibility with legacy exports. Windows batch extraction was not changed.
- Simulated ADB tests exercised multiple filters, duplicate authorities, CSV/JSON/TXT, wireless selection, output failures and partial/disconnected scans; tested comparison and legacy input against the actual catalog. Physical retesting of the new revision is pending.
- All 212 catalog entries remain unchanged.

## 2026-12-29 — SecretCodes companion integration

- Linked Douglas Fresh Habian's SecretCodes utility through the maintainer's fork and pinned companion submodule, preserving original attribution and keeping software separate from the catalog license.
- Added a USB/wireless ADB workflow for Bash and Windows with structured exports, an original offline CSV/JSON comparison helper, and a reviewed contribution workflow.
- Documented the extractor's authority-filtering limitations; registrations and candidate matches are not proof of working codes.
- Updated README, master navigation, contribution guide and issue template. Added local-export ignore rules. No automatic upload or code execution.
- Catalog remains at 212 entries; no existing code row was changed.

## 2026-12-29 — Web research and catalog expansion

- Added 57 distinct exact code strings; the catalog grew from 155 to 212.
- Added 23 documented codes, 14 reported codes, and 20 firmware-only codes; preserved all previous 155 rows verbatim.
- Expanded Samsung display, touch, S Pen, audio, sensor and version diagnostics; added OEM-documented Xiaomi, HTC, Sony and Pixel shortcuts, OnePlus/OPPO and vivo references, historical Google Fi service codes, and standardized network MMI queries and erasure requests.
- Added 18 named web references (74 total), retained risk and evidence classifications, and updated README and navigation counts.
- Verified exact-string uniqueness and source-reference integrity. No newly catalogued code was physically executed.
- Current evidence totals: 49 Documented, 76 Reported, 30 Firmware only, and 57 Unverified.

## 2026-12-29 — Maintainer device verification

- Travis L. Zech confirmed the exact `*#*#88#*#*` sequence opens diagnostics on Samsung Galaxy A16, Galaxy A03s, and other unspecified Samsung models. Firmware builds, carrier variants, and individual subtests were not supplied. The maintainer identified the A03s specifically and proposed a possible MediaTek association, which remains unverified. He further reported a repair-experience pattern of Qualcomm Samsung devices using `*#0*#` and other chipset devices apparently favoring `*#*#88#*#*`; no universal chipset rule is claimed.
- Promoted the entry from Firmware only to Reported (firsthand maintainer verification), changed its risk grouping from Unknown to Test, and retained the original firmware references and import provenance.
- Updated evidence totals: 26 Documented, 62 Reported, 10 Firmware only, 57 Unverified. The catalog remains at 155 unique entries.

## 2026-12-28 — Documentation and navigation refresh

### Improved

- Reorganized Samsung/general-platform entries by their existing operational risk classification, with a browsable index and section navigation.
- Added a README landing section with catalog statistics, quick links, evidence summaries, and instructions for interpreting entries.
- Added contribution guidelines, issue templates for reports and corrections, this changelog, and a standalone license notice referring to the existing CC BY 4.0 terms.

### Preserved

- All **155** exact catalog rows and their definitions, risk ratings, evidence classifications, source links, and import provenance.
- All **56** research reference definitions.
- Existing project attribution, scope, safety warnings and liability language.
- No entries added, removed, physically tested, or reclassified in this documentation refresh.

## 2026-12-28 — Research and evidence audit

[Commit 054d531](https://github.com/traviszech/Android-Dialer-Codes/commit/054d5314010edeb31258ac6a9875409c6d897be2)

- Reviewed all 155 retained entries against published sources.
- Added researched definitions, risk classifications, evidence labels, and 56 linked research references.
- Recorded 26 documented, 61 reported, 11 firmware-only, and 57 unverified entries.
- Kept uncertain variants as research records, without claiming they work.
- Updated README to explain the distinction between code mechanisms and discourage interchangeable syntax assumptions.

## 2026-12-28 — Consolidation and deduplication

[Commit d7117e8](https://github.com/traviszech/Android-Dialer-Codes/commit/d7117e8403da65465b193ac75918bc69398236b8)

- Merged 130 unique input strings from six contributed files with 59 unique entries from the earlier catalog.
- Removed 34 overlapping codes and three repeated occurrences from the previous catalog.
- Added 96 distinct entries and produced a deduplicated list of 155.
- Preserved original descriptions, alternate spellings, and source provenance.

## Prior catalog

[Original master list](https://github.com/traviszech/Android-Dialer-Codes/blob/bc9ced779803b9d337bc3f19038cf6201fbddccc/ANDROID_SECRET_CODES_MASTER_LIST.md) — earlier 62-row reference containing 59 unique code strings.
