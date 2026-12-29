# Contributing to Android Dialer Codes

Thank you for helping improve the catalog maintained by Travis L. Zech. The aim is a technically accurate, traceable reference for Android repair, diagnostics, network engineering, and research.

[Catalog](ANDROID_SECRET_CODES_MASTER_LIST.md) · [Report a new code or verification](https://github.com/traviszech/Android-Dialer-Codes/issues/new?template=code-report.md) · [Report a correction](https://github.com/traviszech/Android-Dialer-Codes/issues/new?template=correction.md)

## Before contributing

- Search the master list for the **complete, literal sequence**, including punctuation and placeholders.
- Distinct syntax variants are separate research entries; do not silently assume their equivalence.
- A repeated report of the same sequence belongs in its existing row, with additional evidence and compatibility notes.
- Do not delete an unresolved historical entry simply because it is not currently supported. Mark it unverified and explain what is known.
- Use only devices and accounts you own or are authorized to service.

> [!WARNING]
> Do not test unknown or destructive commands simply to establish what they do. Firmware, reset, radio configuration, USB routing, network personalization and other settings may have serious consequences. A successful menu launch is not proof that every setting inside it is safe or authorized.

## Discover codes with SecretCodes

Use the [companion extraction and comparison workflow](tools/README.md) to find potential new codes from an Android device you own or are authorized to service. SecretCodes supports USB and wireless ADB, Linux/Bash and Windows, and CSV or JSON exports. The catalog includes an optional local comparison helper.

When reporting a candidate from the extractor, include the package name, exact authority or candidate wrapper, device model and build, and any independently reviewed evidence of the actual `android_secret_code` registration. The updated Bash extractor marks scheme-scoped records, while older Bash and current Windows exports can report unrelated package authorities. Mark unconfirmed candidates as such. The comparison helper distinguishes exact matches, possible numeric/syntax overlaps and new numeric candidates; these are research categories rather than functional confirmation. Do not claim that a registration establishes actual device behavior or safe execution. Review output for private values before sharing, and never upload raw exports. Do not add duplicate sequences: update existing compatibility evidence instead.

## What makes a useful submission?

| Field | What to include |
| :--- | :--- |
| Exact code | The complete string, unchanged, preferably in inline code formatting |
| Input location | Stock Phone dialer, Calculator app, carrier request, template, or other |
| Manufacturer and model | Exact consumer model and model number, if known |
| Software | Android release, OEM UI version, firmware/build ID; CSC or region if relevant |
| Carrier | Carrier/operator if the behavior is carrier-dependent |
| Observed result | Screen or feature opened, response, no response, or error |
| Effects | Information-only, diagnostic action, settings change, data-loss risk, or unknown |
| Evidence | Link to official documentation, service manual, source code, firmware registration, technical report, or redacted observation |
| Verification date | Date of the observation or source review |

If an entry is supported only by documentation or source analysis, state that clearly. Do not describe it as physically tested.

### Protect private data

Never include an IMEI, MEID, serial number, IMSI, ICCID, phone number, network unlock credential, account credential, live location, or unredacted device logs. Redact such fields in screenshots before sharing them. Do not upload proprietary firmware or service manuals for which you lack redistribution permission; link to a legitimate public source instead.

## Evidence levels

| Level | Criteria |
| :--- | :--- |
| **Documented** | A relevant standard, official software/vendor/carrier documentation, or model-specific service manual supports the definition. |
| **Reported** | An identifiable public technical or community report describes the exact form. |
| **Firmware only** | A published firmware excerpt establishes registration or package routing, but not the actual operation. |
| **Unverified** | The exact syntax or claimed behavior cannot be established, including ambiguous templates and probable transcription errors. |

A device-specific observation can supplement any evidence level. It does not make the code universal.

## Risk classifications

| Risk | Meaning |
| :--- | :--- |
| **View** | Information display |
| **Test** | Diagnostic action |
| **Mixed** | May expose writable settings or sensitive information |
| **Change** | Modifies settings, logging, or network service |
| **Destructive** | Possible reset or data loss |
| **Unknown** | Actual effect is not established |

## Pull request checklist

- [ ] The exact code is unique in the catalog (or I updated the existing entry).
- [ ] Existing descriptions, evidence, and provenance are preserved or linked to their prior revision.
- [ ] The best available evidence is cited; uncertain behavior is identified, not guessed.
- [ ] Device/software/carrier limitations and risk classification are explicit.
- [ ] No private identifiers, credentials, sensitive logs, or unauthorized access material are included.
- [ ] Markdown links, tables, and reference labels render correctly.
- [ ] If counts or evidence totals change, the summary tables and badges in the README and master list are updated.
- [ ] Meaningful changes are recorded in [CHANGELOG.md](CHANGELOG.md).

## Run the offline checks

From the repository root, run the same command as the Windows and Linux CI jobs with Python 3.11.

```sh
python -B -m unittest discover -s tools/tests -v
```

The tests use fixtures and simulated devices. They require no phone, ADB connection, private export or submodule checkout. Some simulations print device prompts and example results.

For catalog edits, keep the literal sequences in `KNOWN_CODES.txt` synchronized with the catalog. Check the entry and reference totals in the catalog and README badges. The tests check counts and duplicates. Review source quality and device-specific claims separately.

## License and attribution

Contributions to the original catalog text are intended to be shared under the project's existing [CC BY 4.0 license](LICENSE). Credit contributors and sources appropriately; linked third-party material remains subject to its own terms.

Questions and corrections are welcome through GitHub issues or the author's contact information in the [README](README.md).
