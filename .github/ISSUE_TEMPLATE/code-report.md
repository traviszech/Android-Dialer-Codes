---
name: New code or verification report
about: Contribute a new dialer code or a model-specific observation for an existing entry
title: "[Code report] "
labels: ''
assignees: ''
---

## Exact code

`Enter the full sequence here`

## Report type

- [ ] New entry
- [ ] Verification of an existing entry
- [ ] Additional compatibility information
- [ ] SecretCodes extraction candidate (not functionally verified)

## Device and software

- Manufacturer:
- Model / model number:
- Android version / OEM UI:
- Firmware build:
- Region or CSC:
- Carrier (if relevant):
- Input location (Phone dialer, Calculator, etc.):
- Observation date:

## Function or observed result

Describe what happened, including any error or unsupported response. If this is based on documentation rather than testing, say so.

## Evidence

Link the relevant public documentation, source, or redacted observation. If using [SecretCodes](https://github.com/traviszech/Android-Dialer-Codes/blob/main/tools/README.md), provide the package name and state whether the actual `android_secret_code` registration was confirmed. Do not attach raw exports; unrelated authorities may be present.

## Risk or limitations

Describe known state changes, destructive potential, or uncertainty. Do not execute unknown or destructive commands to complete this report.

## Privacy checklist

- [ ] No private device or subscriber identifiers, unlock credentials, account credentials, or unredacted logs/screenshots are included.
- [ ] I have authorization to service any device involved.
