# 📱 Android Secret Codes (MMI/USSD/Dialer Codes) Master List

<div align="center">

**Android repair · Device diagnostics · Network engineering · Technical research**

[![Catalog entries](https://img.shields.io/badge/catalog-212_entries-2563eb)](ANDROID_SECRET_CODES_MASTER_LIST.md)
[![Research sources](https://img.shields.io/badge/research-73_sources-0d9488)](ANDROID_SECRET_CODES_MASTER_LIST.md#research-sources)
[![Duplicates](https://img.shields.io/badge/duplicate_entries-0-16a34a)](ANDROID_SECRET_CODES_MASTER_LIST.md)
[![License](https://img.shields.io/badge/license-CC_BY_4.0-eab308)](LICENSE)

[**Browse the catalog**](ANDROID_SECRET_CODES_MASTER_LIST.md) · [**Discover codes on your phone**](tools/README.md) · [Contribute](CONTRIBUTING.md) · [Changelog](CHANGELOG.md) · [License](LICENSE)

</div>


A continuously curated, comprehensive archive of hidden **MMI (Man-Machine Interface)** and **USSD codes** for Android devices, including manufacturer-specific diagnostics, hidden service menus, and deep system controls.

The catalog includes local Android secret codes, manufacturer keystrings, network supplementary-service MMI/USSD requests, and a small number of non-dialer inputs or templates. They are not all interchangeable.

---

## Quick navigation

| Resource | Description |
| :--- | :--- |
| [Master code list](ANDROID_SECRET_CODES_MASTER_LIST.md) | Complete searchable reference, with definitions, risk, evidence, and sources |
| [Samsung code index](ANDROID_SECRET_CODES_MASTER_LIST.md#samsung-code-index) | Browse by type of risk and operation |
| [Manufacturer-specific entries](ANDROID_SECRET_CODES_MASTER_LIST.md#ii-manufacturer-specific-engineering-and-diagnostic-codes) | Google Pixel, ASUS, Xiaomi, OnePlus, LG, Huawei, Honor, Motorola, and more |
| [Network supplementary service codes](ANDROID_SECRET_CODES_MASTER_LIST.md#iii-network-supplementary-service-mmi-codes) | Carrier-dependent call management |
| [Research sources](ANDROID_SECRET_CODES_MASTER_LIST.md#research-sources) | Sources used in the verification audit |
| [Discover codes on your phone](tools/README.md) | SecretCodes extractor, USB/wireless ADB, Windows/Bash, and local catalog comparison |
| [Contribution guide](CONTRIBUTING.md) | How to report findings and submit corrections |
| [Changelog](CHANGELOG.md) | Catalog and documentation revision history |

## 🔍 Overview & Scope

### 🧩 What's Inside?
* **Manufacturer-Specific Codes:** Extensive codes for Samsung, Google Pixel, Xiaomi, LG, and many more (see the full list).
* **🛠️ Hidden Service Codes:** Dedicated tools for diagnostics, calibration, and component testing.
* **📡 Network Debugging:** Commands for RIL, RF Band selection, modem controls, and location-based services (LBS).
* **📞 Universal MMI Codes:** Standard codes for call management, forwarding, and status checks.

### 🗺️ Project Scope
The scope has been expanded **beyond Samsung** to include Google, Xiaomi, LG, and many other manufacturers, aiming for a truly universal resource.

---

## 🔎 Discover codes on your Android device

Help expand the catalog with **[SecretCodes](tools/README.md)**, created by [Douglas Fresh Habian / Fresh Forensics, LLC](https://github.com/DouglasFreshHabian/SecretCodes). Our [companion fork](https://github.com/traviszech/SecretCodes) supports USB and wireless ADB, Bash and Windows batch scripts, and CSV/JSON exports. No root is required on supported devices.

Extract candidate package authorities from your own or authorized devices, use the local comparison helper to separate exact matches, possible syntax variants and new numeric candidates, and submit reviewed findings for inclusion. Updated Bash exports carry scheme evidence and support explicit output directories. Extraction alone does not prove a code works, and not every firmware/carrier code is discoverable this way.

**[Get started with the extractor and submission workflow](tools/README.md)** · [Report a finding](https://github.com/traviszech/Android-Dialer-Codes/issues/new?template=code-report.md)

The experimental [controlled dialpad test](tools/README.md#5-controlled-dialpad-testing-experimental) is also available for a small fixed list of approved information-only codes. It tests one code through individual ADB keypad taps; it never executes arbitrary CSV candidates.

## How to use the catalog

1. Search for the exact sequence rather than only its numeric portion.
2. Read the definition, applicable device context, risk and evidence columns.
3. Review the linked source for the exact syntax and supported model or software.
4. Do not execute unknown, configuration-changing, or destructive entries casually.
5. Report the result with the device model, firmware/build and carrier if applicable, without including identifying device information.

## ⚠️ CRITICAL WARNINGS & DISCLAIMER

> [!WARNING]
> Hidden commands may execute immediately. A menu's presence does not guarantee authorization or safe operation.

### 🛑 Safety First: Use With Caution
Some codes will reboot your phone, reset network configurations, or access secure hardware menus. **Do not execute any code you do not fully understand.**

### 📝 Code Syntax Variations
**IMPORTANT:** Exact syntax matters. Do not substitute a different wrapper or attempt an unverified code. Some entries are retained as historical reports, incomplete templates, or likely transcription errors. Consult the master list's evidence and risk classifications before use.

#### ⚖️ LIABILITY AND INDEMNITY DISCLAIMER
**THIS LIST IS PROVIDED "AS IS," WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHOR, CONTRIBUTORS, OR COPYRIGHT HOLDER BE LIABLE FOR ANY CLAIM, DAMAGES, OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF, OR IN CONNECTION WITH THE USE OF THIS LIST OR THE CODES CONTAINED WITHIN.**

* **Assumption of Risk:** By using any code from this list, the user **voluntarily assumes all risks** associated with such use, including, but not limited to, data loss, device malfunction, voiding of warranties, and potential legal complications.
* **User Responsibility:** The user is solely and entirely responsible for verifying the safety and functionality of any code before execution.

---

## Research status (2026-12-29)

All **212 entries** have been reviewed against public documentation and each now has a definition, risk rating, evidence status, and linked sources:

| Evidence level | Entries | Meaning |
| :--- | ---: | :--- |
| 🟢 **Documented** | 49 | Official documentation, standard, source code or model-specific service manual. |
| 🔵 **Reported** | 76 | Secondary technical, community, or firsthand maintainer report. |
| 🟡 **Firmware only** | 30 | Keystring registration confirmed in a published firmware excerpt; operation not confirmed. |
| ⚪ **Unverified** | 57 | Exact syntax or function not established; included for provenance, not as recommendations. |
| **Total** | **212** | All source strings retained; 57 new entries. |

The 2026-12-29 web-research expansion adds 57 distinct entries, including new OEM hardware diagnostics, legacy service menus, firmware-listed Samsung tests and standardized carrier MMI requests. No newly added code was physically tested.

No entries were physically tested during the original research audit. On 2026-12-29, the maintainer reported firsthand confirmation of the `*#*#88#*#*` diagnostics menu on Galaxy A16 and A03s. The maintainer's repair experience suggests Qualcomm-based Samsung devices favor `*#0*#`, while non-Qualcomm devices may favor `*#*#88#*#*`; chipset exclusivity remains unverified. We welcome model-, chipset-, carrier-, and software-build-specific test results.

---

## 📥 Access the Master List

The single source of truth containing all categorized and documented codes resides in this file:

➡️ **[Full Master Code List (`ANDROID_SECRET_CODES_MASTER_LIST.md`)](https://github.com/traviszech/Android-Dialer-Codes/blob/main/ANDROID_SECRET_CODES_MASTER_LIST.md)**

---

## 📢 Contributions Welcome

Please see the [contribution guide](CONTRIBUTING.md) or [open an issue](https://github.com/traviszech/Android-Dialer-Codes/issues/new/choose) to submit a new entry or correction, including your evidence and device/build details.

This project aims to be the most complete archive available. If you have a working code that is not listed, know a manufacturer menu I missed, or find an error, please reach out!

* **Author:** Travis L. Zech
* **Email:** `traviszech@hotmail.com`
* **GitHub Repository:** [https://github.com/traviszech/Android-Dialer-codes](https://github.com/traviszech/Android-Dialer-Codes)

---

## 📝 License

This list is provided under the **Creative Commons Attribution 4.0 International (CC BY 4.0) License**.

**Original Source Credit:** Travis L. Zech

See [LICENSE](LICENSE) for the canonical license reference and suggested attribution format.

