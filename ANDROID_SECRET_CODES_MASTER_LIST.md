# 📱 Android Secret Codes (MMI/USSD/Dialer Codes) Master List

A categorized, deduplicated reference of Android dialer sequences, MMI (Man-Machine Interface), USSD, manufacturer-specific diagnostics, hidden menus, and testing tools. Entries originate from the original list, contributed source files and subsequent web research; device-level behavior has not been independently verified except where a firsthand observation is attributed.

> [!IMPORTANT]
> **212 catalog entries • 73 research references • 0 duplicate entries.** This is a reference catalog, not a guaranteed list of executable commands. Review the risk and evidence columns before using any entry.

## Catalog navigation

| Where to go | What you will find |
| :--- | :--- |
| [Research audit](#research-audit--2026-12-28) | Evidence levels, counts, and research methodology |
| [Samsung code index](#samsung-code-index) | Information, test, engineering, configuration, destructive, and unresolved entries |
| [Manufacturer-specific codes](#ii-manufacturer-specific-engineering-and-diagnostic-codes) | Brand-specific codes and service menus |
| [Network supplementary services](#iii-network-supplementary-service-mmi-codes) | Carrier MMI requests for call management |
| [Research sources](#research-sources) | Linked standards, manuals, technical documentation, and reports |
| [Discover codes on your phone](tools/README.md) | SecretCodes ADB extractor and local comparison workflow |
| [Contribution guide](CONTRIBUTING.md) | Submit corrections, new codes, or model/build-specific verification |
| [Change history](CHANGELOG.md) | Repository updates and historical revisions |


***

## 🤝 CONTRIBUTIONS & ATTRIBUTION

If you are aware of an Android secret code for any manufacturer that is not included in this list, please contact the original author.

* **Author:** Travis L. Zech
* **Email:** traviszech@hotmail.com
* **GitHub Repository:** [https://github.com/traviszech/Android-Dialer-Codes](https://github.com/traviszech/Android-Dialer-Codes)

### License and Attribution

This list is provided under the **Creative Commons Attribution 4.0 International (CC BY 4.0) License**. See [LICENSE](LICENSE) for the attribution notice and canonical license links.

**Original Source Credit:** Travis L. Zech

### ⚠️ CRITICAL WARNINGS & DISCLAIMER

#### Code Syntax Variations

**IMPORTANT:** Due to manufacturer, dialer, firmware and carrier variations, some codes may not work as listed. Historically reported syntax patterns include `*#XXXX#`, `*#*#XXXX#*#*`, and `##XXXX##`. These patterns are not automatically interchangeable. Distinct spellings are listed separately to preserve the source data; some may be incomplete or erroneous. Do not experiment with unknown or destructive syntax. Some sequences execute immediately; others require pressing Call.

#### ⚖️ LIABILITY AND INDEMNITY DISCLAIMER

**THIS LIST IS PROVIDED "AS IS," WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHOR, CONTRIBUTORS, OR COPYRIGHT HOLDER BE LIABLE FOR ANY CLAIM, DAMAGES, OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF, OR IN CONNECTION WITH THE USE OF THIS LIST OR THE CODES CONTAINED WITHIN.**

* **No Legal Advice:** This list and its associated documentation are for **educational, informational, and experimental purposes only**. It does not constitute, and should not be relied upon as, professional advice (legal, technical, financial, or otherwise).
* **Assumption of Risk:** By using any code from this list, the user **voluntarily assumes all risks** associated with such use, including, but not limited to, data loss, device malfunction, voiding of warranties, and potential legal complications arising from misuse.

***

## Research audit — 2026-12-28

All **155** previously catalogued input strings/templates have been reviewed against public technical documentation, standards, source code, service manuals, firmware excerpts and repair/community reports. None were physically executed during this audit. Exact spelling matters: a matching numeric portion does not establish that the original string works.

| Evidence status | Entries | Meaning |
| :--- | ---: | :--- |
| Documented | 49 | A relevant standard, official software or vendor/carrier documentation, or a model-specific service manual supports the definition (sometimes a template rather than an executable string). |
| Reported | 76 | Public technical or community reports, including firsthand maintainer observations, describe this exact form; not equivalent to independent device testing or OEM certification. |
| Firmware only | 30 | Exact keystring appears in a community-published firmware excerpt; the registration or target package is evidence of existence, not proof of the claimed operation or accessibility. |
| Unverified | 57 | Exact spelling or claimed functionality could not be substantiated; references, where supplied, are comparisons or context, **not** evidence that the entry works. |
| **Total** | **212** | All original strings retained; 57 new exact strings added. |

**2026-12-29 update:** One firmware-only entry was promoted to Reported after firsthand maintainer verification of the diagnostics-menu launch on Galaxy A16 and Galaxy A03s. The original research audit did not include physical testing; this observation is separately attributed.

**2026-12-29 expansion:** Compared the 155-entry catalog with OEM support pages, service instructions, AOSP/3GPP references, carrier documentation, technical reports and a community-published Samsung factory-test XML. Added 57 distinct exact strings (23 Documented, 14 Reported, 20 Firmware only), without removing or modifying the existing records. Added 18 named research references. No new code was physically executed; applicability remains model/build/carrier dependent.

Risk: **View** = information display; **Test** = diagnostic action; **Mixed** = may expose writable settings or sensitive information; **Change** = modifies settings, logging or network service; **Destructive** = possible data loss/reset; **Unknown** = actual effect not established. No category guarantees safety.

### Data provenance

- All 155 distinct source strings/templates from the prior master are retained once, along with 57 independently sourced additional strings (including supported alternatives to earlier unverified spellings). Reported syntax errors remain explicitly identified; exact variants remain separate records.
- The Import column retains the contributed filenames where available (source labels, not files in this repository). The [pre-audit master list](https://github.com/traviszech/Android-Dialer-Codes/blob/d7117e8403da65465b193ac75918bc69398236b8/ANDROID_SECRET_CODES_MASTER_LIST.md) preserves the original wording and detailed contributor claims.
- AOSP secret-code dispatch uses a specific syntax; manufacturer keystrings, Calculator passwords, carrier MMI/USSD, and templates are different mechanisms. See [Android dialer source][dial] and [3GPP MMI standard][std].
- Model, carrier, region, dialer, and build can block or change behavior. Engineering menu access does not establish ADB access or service authorization.
- Additional contributor contact in the supplied list: traviszech@gmail.com; https://github.com/traviszech.

***

## I. Samsung / General Android Codes

### Samsung code index

For a known sequence, use your browser’s Find command to search the exact code. The groups below organize all Samsung/general-platform entries by their existing risk classification, not by how strongly their behavior is supported.

| Browse by risk | Entries |
| :--- | ---: |
| [Information and status](#information-and-status) | 24 |
| [Hardware and diagnostic tests](#hardware-and-diagnostic-tests) | 28 |
| [Engineering and mixed-access menus](#engineering-and-mixed-access-menus) | 24 |
| [Configuration-changing commands](#configuration-changing-commands) | 18 |
| [Reset and destructive operations](#reset-and-destructive-operations) | 10 |
| [Unknown or unresolved behavior](#unknown-or-unresolved-behavior) | 38 |

### Information and status

Readouts for identity, firmware, device status, and network information.

| Code | Researched definition / compatibility | Risk | Evidence | Sources | Import provenance |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `*#06#` | Presents the device IMEI; some phones also display serial, MEID or multiple SIM-slot identifiers. | View | **Documented** | [std][std], [imei][imei] | 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `*#1234#` | Shows Samsung installed firmware identifiers such as AP (application processor), CP (baseband) and CSC (regional/carrier configuration). | View | **Reported** | [tech][tech], [ftl][ftl], [a56][a56] | 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `*#12580*369#` | Reports firmware identifiers, hardware revision and RF calibration date; calibration date is not necessarily the exact manufacture date. | View | **Reported** | [tech][tech], [ftl][ftl] | 1.txt, 4.txt, 5.txt, To Add.txt |
| `*#44336#` | Displays software build/version data, which may include compilation date and change-list number. | View | **Reported** | [tech][tech], [guru][guru] | 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `*#07#` | Electronic regulatory marking on devices implementing 3GPP e-marking; may show SAR and other compliance data, not a live RF measurement. | View | **Documented** | [std][std] | 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `*#232337#` | Displays the Bluetooth adapter address on supported legacy firmware; privacy restrictions may apply. | View | **Reported** | [guru][guru], [s2][s2] | Prior master list |
| `*#232338#` | Displays WLAN hardware MAC address on supported legacy firmware; not necessarily the randomized MAC used for a particular network. | View | **Reported** | [guru][guru] | 5.txt |
| `*#3264#` | Displays RAM version or module information, rather than a universal live memory-use or health test. | View | **Reported** | [ftl][ftl], [pdf][pdf] | 5.txt |
| `*#*#426#*#*` | Google Play services Firebase Cloud Messaging diagnostics for push connection state and events; not Pixel-specific. | View | **Reported** | [fcm][fcm] | Prior master list |
| `*#0782#` | Shows device/PDA real-time clock information such as date and time, on supported firmware. | View | **Reported** | [ftl][ftl], [beebom][beebom] | 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `*#1111#` | FTA software version identifier on compatible Galaxy firmware; not a dependable universal flash-counter interpretation. | View | **Reported** | [tech][tech], [a56][a56] | 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `*#2222#` | Factory hardware revision identifier; a displayed revision is not by itself proof of a repair or replaced part. | View | **Reported** | [tech][tech], [beebom][beebom], [a56][a56] | 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `*#8888#` | Reported legacy Samsung hardware-version display; applies to older models and may differ from current FTA revision screen. | View | **Reported** | [gsmforum][gsmforum] | 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `*#9999#` | Samsung factory software-version display reported for T-Mobile builds (AP/CP/FTA software identifiers); not necessarily universal. | View | **Reported** | [ftl][ftl], [ftl2][ftl2] | 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `*#32489#` | Legacy service-mode ciphering information screen, reporting cellular encryption status where supported; not a means of decrypting traffic. | View | **Reported** | [guru][guru], [tech][tech] | 2.txt, 3.txt, 4.txt, To Add.txt |
| `*#7465625#` | Legacy phone personalization/network-lock status screen; can display lock categories but does not unlock a phone. | View | **Reported** | [guru][guru], [gsmforum][gsmforum] | 5.txt |
| `*#5238973#` | Samsung factory-test XML identifies a screen for the installed LCD/display type. | View | **Firmware only** | [ftl][ftl] | Web research (2026-12-29) |
| `*#99732#` | Samsung factory-test XML identifies build timestamp and change-list information; not necessarily device manufacture date. | View | **Firmware only** | [ftl][ftl] | Web research (2026-12-29) |
| `*#877#` | Registered factory-test entry for viewing touch-panel test results. | View | **Firmware only** | [ftl][ftl] | Web research (2026-12-29) |
| `*#1105#` | Registered Samsung factory-test entry for viewing recorded failure history; not a complete component-health assessment. | View | **Firmware only** | [ftl][ftl] | Web research (2026-12-29) |
| `*#7547#` | Samsung factory-test XML describes viewing test-history records stored in nonvolatile memory. | View | **Firmware only** | [ftl][ftl] | Web research (2026-12-29) |
| `*#272447#` | Registered Samsung AP-chip test information, including silicon characterization fields (PVS and IDDQ); model-dependent. | View | **Firmware only** | [ftl][ftl] | Web research (2026-12-29) |
| `*#3282*727336#` | Reported legacy Samsung screen for system, storage and data-usage information. Do not assume the same fields on modern Galaxy builds. | View | **Reported** | [pdf][pdf] | Web research (2026-12-29) |
| `*#*#8255#*#*` | Historic Google Talk service monitor shortcut on early Android/Google apps. Google Talk is retired; current availability is not established. | View | **Reported** | [askvg][askvg] | Web research (2026-12-29) |

[Back to Samsung code index](#samsung-code-index) · [Back to catalog navigation](#catalog-navigation)

### Hardware and diagnostic tests

Diagnostic operations on device hardware or services.

| Code | Researched definition / compatibility | Risk | Evidence | Sources | Import provenance |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `*#0*#` | Samsung factory hardware test panel for display, touch, sensors, audio and other fitted components; menu options depend on the device. **Maintainer field observation (2026-12-29):** All Qualcomm-based Samsung devices encountered in his repair work used this code for diagnostics. This is not evidence of Qualcomm exclusivity; see also the `*#*#88#*#*` entry. | Test | **Documented** | [samsung][samsung], [ftl][ftl]; maintainer repair experience | 1.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `*#7353#` | Quick diagnostic menu on older Galaxy devices for a selection of hardware tests. | Test | **Reported** | [quick][quick], [guide][guide] | 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `*#0283#` | Audio-path loopback checks receiver, speaker and headset/microphone paths on supported Samsung devices. | Test | **Reported** | [ftl][ftl], [tech][tech] | 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `*#0289#` | Legacy melody or audio-output test; exact test options depend on model. | Test | **Reported** | [guru][guru] | Prior master list |
| `*#0673#` | Factory sound-output test selecting receiver, speaker or headset and playing test tones. | Test | **Reported** | [ftl][ftl], [guru][guru] | Prior master list |
| `*#232331#` | Bluetooth radio diagnostic test menu on legacy handsets. | Test | **Reported** | [guru][guru] | 5.txt |
| `*#232339#` | WLAN radio test mode for diagnostic checks on supported older devices. | Test | **Reported** | [guru][guru] | 5.txt |
| `*#*#0842#*#*` | Reported legacy vibration and backlight test for checking basic display illumination and haptic hardware. | Test | **Reported** | [guide][guide], [legacy][legacy] | Prior master list |
| `*#*#2664#*#*` | Reported legacy touchscreen diagnostic screen for checking touch response. | Test | **Reported** | [guide][guide] | Prior master list |
| `*#0588#` | Proximity sensor diagnostic used to check whether nearby objects are detected. | Test | **Reported** | [ftl][ftl], [guru][guru] | 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `*#0589#` | Ambient-light sensor diagnostic for lux/brightness response on compatible Samsung phones. | Test | **Reported** | [ftl][ftl], [beebom][beebom] | 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `*#77692#` | Proximity/light sensor test reported on some Galaxy builds; community reports that availability changed with One UI 7. | Test | **Reported** | [prox][prox], [a56][a56] | 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `*#4562580#` | Camera optical-image-stabilization diagnostic on supported Galaxy camera modules; tests mechanical stabilization. | Test | **Reported** | [ois][ois], [a56][a56] | 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `*#8928378#` | Samsung Ultra-Wideband (UWB) diagnostic/ranging application on devices with compatible hardware; not a generic cellular ranging test. | Test | **Reported** | [uwb][uwb], [a56][a56] | 1.txt, 4.txt, 5.txt, To Add.txt |
| `*#*#7262626#*#*` | Legacy Android field-test shortcut reported for some devices; ASUS-specific support and exact diagnostic fields are not established. | Test | **Reported** | [guide][guide] | Prior master list |
| `*#*#88#*#*` | Opens a Samsung diagnostics/test menu on supported models. **Maintainer-verified:** Travis L. Zech confirms this exact sequence works on Galaxy A16 and Galaxy A03s, as well as other unspecified Samsung models (reported 2026-12-29). Published firmware tables also register this keystring with Samsung's factory-keystring handler on a manufacturer-specific build category. The maintainer suspects a MediaTek chipset association: [Galaxy A03s uses MediaTek Helio P35](https://image-us.samsung.com/SamsungUS/samsungbusiness/pdfs/spec-sheet/Galaxy-A03s-Series-Spec-Sheet-Generic.pdf), while [Galaxy A16 variants use MediaTek Helio G99, Dimensity 6300, or Exynos 1330](https://images.samsung.com/is/content/samsung/assets/global/ir/docs/2026_1Q_Interim_Report.pdf#page=185). The maintainer further reports that non-Qualcomm Samsung devices encountered in his repair work appear to favor this code, while Qualcomm-based devices encountered used the `*#0*#` diagnostic code. This is a field-observed pattern, not a verified rule; individual Exynos and Unisoc models and the tested A16 variant have not been identified. Factory firmware may also determine availability. Specific menu functions, firmware builds, carrier variants, and broader compatibility remain unverified. | Test | **Reported** | [a56][a56], [note][note]; maintainer firsthand report (2026-12-29) | 1.txt, 4.txt, To Add.txt |
| `*#4378873#` | Samsung factory-test XML identifies a gesture sensor readout and direction test on devices with that hardware. | Test | **Firmware only** | [ftl][ftl] | Web research (2026-12-29) |
| `*#1004#` | Factory-test XML lists a speaker test using several audio samples to check left/right or stereo output. | Test | **Firmware only** | [ftl][ftl] | Web research (2026-12-29) |
| `*#7736#` | Registered Samsung S Pen detection/count test; requires compatible digitizer hardware. | Test | **Firmware only** | [ftl][ftl] | Web research (2026-12-29) |
| `*#77368378#` | Registered Samsung S Pen grid test with position and pressure readouts. | Test | **Firmware only** | [ftl][ftl] | Web research (2026-12-29) |
| `*#77361379#` | Registered S Pen diagnostic with accuracy, pressure, straightness and hover test options. | Test | **Firmware only** | [ftl][ftl] | Web research (2026-12-29) |
| `*#3736#` | Registered Samsung S Pen accuracy/pressure and line-detection tests. | Test | **Firmware only** | [ftl][ftl] | Web research (2026-12-29) |
| `*#46837#` | Registered touch-panel sensitivity test for use with gloves on applicable hardware. | Test | **Firmware only** | [ftl][ftl] | Web research (2026-12-29) |
| `*#80#` | Registered Samsung touch-panel electrical-noise test; actual device availability unknown. | Test | **Firmware only** | [ftl][ftl] | Web research (2026-12-29) |
| `*#0775#` | Registered Samsung receiver and speaker test with multiple tone frequencies. | Test | **Firmware only** | [ftl][ftl] | Web research (2026-12-29) |
| `*#4327#` | Registered Samsung HDCP check; exact interface and applicable outputs not established. | Test | **Firmware only** | [ftl][ftl] | Web research (2026-12-29) |
| `*#2664#` | Legacy Samsung touch-screen pointer-location/response test. Distinct exact spelling from the wrapped Android code. | Test | **Reported** | [ftl][ftl], [pdf][pdf] | Web research (2026-12-29) |
| `*#*#1472365#*#*` | Reported early Android GPS diagnostic shortcut; underlying hardware and firmware determine availability. | Test | **Reported** | [askvg][askvg] | Web research (2026-12-29) |

[Back to Samsung code index](#samsung-code-index) · [Back to catalog navigation](#catalog-navigation)

### Engineering and mixed-access menus

Menus that may expose diagnostic information, logging, or configuration changes.

| Code | Researched definition / compatibility | Risk | Evidence | Sources | Import provenance |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `*#0011#` | Samsung radio service screen showing serving cell, signal measurements and radio configuration; available fields vary by modem and firmware. | Mixed | **Reported** | [tech][tech], [beebom][beebom], [a56][a56] | 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `*#0228#` | Battery fuel-gauge readings, including voltage, temperature and charge level; some builds include a fuel-gauge reset, not a battery repair. | Mixed | **Reported** | [ftl][ftl], [beebom][beebom] | 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `*#197328640#` | Legacy Samsung service-mode menu for diagnostics and engineering settings; observed on older Galaxy firmware. | Mixed | **Reported** | [s2][s2] | 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `*#34971539#` | Camera-module firmware identification and status menu; firmware-management options can vary by build. | Mixed | **Reported** | [tech][tech], [a56][a56] | 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `*#9900#` | Samsung SysDump log-collection and troubleshooting utility; may also expose log deletion, debug-level and other settings. | Mixed | **Documented** | [knox][knox] | 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `*#*#4636#*#*` | AOSP Testing Settings shortcut; handset/network information and other diagnostic pages vary by Android build. Not an ADB enable command. | Mixed | **Documented** | [settings][settings], [dial][dial] | 1.txt, 4.txt, 5.txt, To Add.txt |
| `*#1575#` | Legacy Samsung GPS control/test menu used to inspect or adjust positioning diagnostics. | Mixed | **Reported** | [guru][guru], [pdf][pdf] | Prior master list |
| `*#73#` | Reported engineering/service entry on select US carrier Galaxy builds, including radio-band options; firmware registration does not guarantee user access. | Mixed | **Reported** | [tech][tech], [a56][a56] | 1.txt, 4.txt, To Add.txt |
| `*#0514#` | Reported legacy alternate entry to system dump/log diagnostics; current availability unknown. | Mixed | **Reported** | [pdf][pdf] | 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `*#35789#` | Samsung factory diagnostic entry commonly identified as MCD test; reported password-protected. Exact subtests and acronym expansion not established. | Mixed | **Reported** | [a56][a56], [mcd][mcd] | 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `*#77467#` | IMS information or registration-test entry used in a documented telecom test workflow. Available menus vary by firmware; not guaranteed to enable VoLTE or RCS. | Mixed | **Reported** | [patent][patent] | 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `*#2683662#` | Advanced Samsung service-mode entry for radio/engineering diagnostics; menus and modification privileges depend on firmware. | Mixed | **Reported** | [tech][tech], [a56][a56] | 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `*#6628378#` | Firmware routes to Samsung OMC agent (regional/carrier customization management); exact exposed screen and writable options unconfirmed. | Mixed | **Firmware only** | [a56][a56], [note][note] | 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `*#7412365#` | Legacy Samsung camera firmware/version menu; do not initiate firmware updates merely to check versions. | Mixed | **Reported** | [guru][guru] | 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `*#7412365*` | Exact Samsung keystring routes to the factory camera package; camera module/version functionality is plausible but exact screen not confirmed. | Mixed | **Firmware only** | [a56][a56], [note][note] | 1.txt, 4.txt, To Add.txt |
| `*#3214789650#` | Location-based-services (LBS) test mode on older Samsung firmware for positioning diagnostics. | Mixed | **Reported** | [tech][tech], [guru][guru] | 5.txt |
| `*#0842#` | Legacy Samsung vibration and service LED test; factory XML also describes adjustable test values. Distinct from the wrapped Android sequence. | Mixed | **Reported** | [ftl][ftl], [wikigain][wikigain] | Web research (2026-12-29) |
| `*#7769#` | Reported legacy Samsung proximity sensor menu. The factory XML describes threshold adjustment as well as sensor readouts; changing values may affect screen behavior. | Mixed | **Reported** | [ftl][ftl], [wikigain][wikigain] | Web research (2026-12-29) |
| `*#22235#` | Registered Samsung accelerometer X/Y/Z readout and calibration menu; calibration can change sensor behavior. | Mixed | **Firmware only** | [ftl][ftl] | Web research (2026-12-29) |
| `*#435517#` | Registered Samsung grip sensor selection and calibration menu; writable calibration may be present. | Mixed | **Firmware only** | [ftl][ftl] | Web research (2026-12-29) |
| `*#86824#` | Registered Samsung touch-key firmware information and sensitivity menu; firmware update and sensitivity options are listed. | Mixed | **Firmware only** | [ftl][ftl] | Web research (2026-12-29) |
| `*#8778378#` | Registered Samsung touch-panel/hover test with data output to storage; may create logs. | Mixed | **Firmware only** | [ftl][ftl] | Web research (2026-12-29) |
| `*#526#` | Reported legacy Samsung WLAN engineering mode. May expose radio test controls; not a general Wi-Fi troubleshooting screen. | Mixed | **Reported** | [pdf][pdf] | Web research (2026-12-29) |
| `*#*#759#*#*` | Reported Google RLZ debugging interface on some GMS devices; may display identifiers and app-installation information. Availability and options depend on software. | Mixed | **Reported** | [iqoo][iqoo], [diagnose][diagnose] | Web research (2026-12-29) |

[Back to Samsung code index](#samsung-code-index) · [Back to catalog navigation](#catalog-navigation)

### Configuration-changing commands

Entries that request a change to device settings, logging, or service behavior.

| Code | Researched definition / compatibility | Risk | Evidence | Sources | Import provenance |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `*#0808#` | Samsung USB interface configuration, e.g. selecting media transfer or diagnostic interfaces. Changing the mode may disrupt USB connectivity. | Change | **Reported** | [tech][tech], [beebom][beebom], [a56][a56] | 5.txt |
| `*#2663#` | Component firmware screen for touch panel, touch keys and, on applicable models, sensor hub, Wi-Fi and Bluetooth; update actions may be present. | Change | **Reported** | [ftl][ftl], [tech][tech] | 1.txt, 4.txt, 5.txt, To Add.txt |
| `*#9090#` | Diagnostic interface routing and logging configuration; some builds expose modem diagnostic output routing between USB and serial interfaces. | Change | **Reported** | [tech][tech], [a56][a56] | 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `*#301279#` | Legacy HSDPA/HSUPA control screen for 3G radio data behavior; not relevant to all modern 4G/5G deployments. | Change | **Reported** | [guru][guru], [guide][guide] | Prior master list |
| `#00rtsp00` | Password for the Smart View About-screen developer menu on certain versions; not a normal dialer code. Availability varies. | Change | **Reported** | [smart][smart] | 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `#00sv00` | Older Smart View developer-menu password; not a normal dialer code. Later versions may reject it. | Change | **Reported** | [smartold][smartold] | 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `*#0523#` | Legacy Samsung display adjustment/contrast menu reported on pre-Android models (SGH-2100); Android LCD calibration equivalence is unverified. | Change | **Reported** | [contrast][contrast] | 2.txt, 3.txt, 4.txt, To Add.txt |
| `*#1106#` | Factory grip-sensor enable/disable control, rather than just a passive grip test; availability depends on hardware. | Change | **Reported** | [ftl][ftl], [ftl2][ftl2], [a56][a56] | 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `*#2263#` | Samsung radio-frequency band selection menu; adjusting enabled bands may affect registration, coverage and service. | Change | **Reported** | [guru][guru], [s2][s2] | 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `*#*#2627#*#*` | Android CellBroadcast CMAS test-mode shortcut on supported implementations; enables access to test emergency-alert options rather than sending an alert. | Change | **Documented** | [cmas][cmas], [a56][a56] | 1.txt, 4.txt, To Add.txt |
| `*#7284#` | Legacy USB/I2C interface-control menu on Samsung hardware; current availability and exact effect are model-dependent. | Change | **Reported** | [guru][guru] | 5.txt |
| `*#7594#` | Factory shutdown behavior settings, including single-key power/reset behavior on older models; can modify settings. | Change | **Reported** | [ftl][ftl], [guru][guru] | 5.txt |
| `*#66336#` | Sequence registered to Samsung ServiceMode app; contributor label says CP debug level (communications/baseband processor). Actual settings/behavior not independently confirmed. | Change | **Firmware only** | [a56][a56], [note][note] | 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `*#872564#` | Legacy Samsung USB logging control; changes diagnostic logging and is not equivalent to authorizing ADB. | Change | **Reported** | [guru][guru], [tech][tech] | 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `*#88277*66#` | Exact keystring registered on Samsung firmware; contributor describes Galaxy Store debug enable. Switch target and effects not independently confirmed. | Change | **Firmware only** | [a56][a56], [note][note] | 1.txt, 4.txt, 5.txt, To Add.txt |
| `*#22558463#` | Resets the Galaxy call-duration usage counter on reported firmware. Does not erase call records or alter carrier billing records. | Change | **Reported** | [tech][tech], [a56][a56] | 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `*#88277*633#` | Exact Samsung keystring registered; contributor reports Galaxy Store debug disable. Switch target and effect not independently established. | Change | **Firmware only** | [a56][a56], [note][note] | 1.txt, 4.txt, 5.txt, To Add.txt |
| `*#*#2432546#*#*` | Legacy Android Google check-in request (CHECKIN), documented in an older technical guide; requests a service check-in and does not guarantee an OTA update. Modern support unknown. | Change | **Documented** | [ccn][ccn] | Web research (2026-12-29) |

[Back to Samsung code index](#samsung-code-index) · [Back to catalog navigation](#catalog-navigation)

### Reset and destructive operations

Potential data loss, factory reset, or other destructive behavior.

> [!WARNING]
> Entries in this group are retained for research and reference. Do not assume they can be executed safely or that a confirmation prompt will be shown.

| Code | Researched definition / compatibility | Risk | Evidence | Sources | Import provenance |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `*2767*3855#` | Legacy master reset reported to erase user/device data immediately. Do not infer that it reinstalls Android; no confirmation or recovery is guaranteed. | Destructive | **Reported** | [beebom][beebom], [s2][s2] | Prior master list |
| `*#*#7780#*#*` | Reported factory-data-reset shortcut on older devices; scope and prompting are firmware dependent. Treat all stored data as at risk. | Destructive | **Reported** | [tech][tech], [beebom][beebom] | Prior master list |
| `#272*IMEI#` | Unverified CSC/sales-code template lacking the documented initial star; CSC changes may reset a device. Do not execute this form. The comparison source documents `*#272*IMEI#` as a model-dependent template. | Destructive | **Unverified** | [tech][tech] | 5.txt |
| `#272IMEI#` | Unverified incomplete CSC template; separators differ from the documented form. Treat as unsafe, not an executable code. | Destructive | **Unverified** | [tech][tech] | 2.txt, 3.txt, 4.txt, To Add.txt |
| `##7780##*` | Unverified compressed factory-reset-like sequence; do not dial or assume any confirmation prompt. | Destructive | **Unverified** | [tech][tech], [dial][dial] | 2.txt, 3.txt, 4.txt, To Add.txt |
| `##7780#*` | Unverified truncated factory-reset-like sequence; actual action and prompt are unknown. | Destructive | **Unverified** | [tech][tech], [dial][dial] | 5.txt |
| `#7780#` | Unverified shortened reset-like spelling; distinct from the legacy factory-reset sequence documented elsewhere. | Destructive | **Unverified** | [tech][tech], [dial][dial] | 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `*#7785#` | Samsung firmware registers this sequence, but the claimed firmware update versus reset behavior cannot be substantiated. Treat as potentially destructive. | Destructive | **Firmware only** | [a56][a56], [note][note] | 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `2767*3855#` | Unverified reset-like spelling missing the initial star from legacy master reset. Never treat as a harmless alternative. | Destructive | **Unverified** | [beebom][beebom] | 5.txt |
| `27673855#` | Unverified fully collapsed master-reset-like string; effect unknown, retain only for provenance. | Destructive | **Unverified** | [beebom][beebom] | 2.txt, 3.txt, 4.txt, To Add.txt |

[Back to Samsung code index](#samsung-code-index) · [Back to catalog navigation](#catalog-navigation)

### Unknown or unresolved behavior

Historical claims and unresolved variants; not recommended for execution.

> [!WARNING]
> Entries in this group are retained for research and reference. Do not assume they can be executed safely or that a confirmation prompt will be shown.

| Code | Researched definition / compatibility | Risk | Evidence | Sources | Import provenance |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `#0#` | Reported abbreviated hardware-test shortcut; exact sequence not established. Samsung documents the distinct sequence in `*#0*#` entry. | Unknown | **Unverified** | [samsung][samsung] | 2.txt, 5.txt, To Add.txt |
| `*#06#*` | Unverified extra-trailing-star variant of the standardized IMEI-display sequence; not documented as equivalent. | Unknown | **Unverified** | [std][std], [dial][dial] | 1.txt, 4.txt, To Add.txt |
| `#78` | Unverified short carrier or test sequence. No independent handset-specific diagnostic behavior established. | Unknown | **Unverified** | [dial][dial] | 2.txt, 3.txt, 4.txt, To Add.txt |
| `*#135#` | Claimed own-number query; comparison source documents `*135#` instead, a carrier-dependent USSD request. This exact form is not independently established. | Unknown | **Unverified** | [tech][tech] | 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `*#0763#` | Claimed sensor-hub firmware maintenance shortcut; exact sequence unsupported by located evidence. Known component-firmware menu is separately listed. | Unknown | **Unverified** | [ftl][ftl] | 2.txt, 3.txt, 4.txt, To Add.txt |
| `*#0808#*` | Unverified extra-star variant of Samsung USB settings; evidence supports the separate normal USB configuration sequence. | Unknown | **Unverified** | [a56][a56] | 1.txt, 4.txt, To Add.txt |
| `*#0827#` | Claimed automatic hardware-test shortcut; no reliable evidence links this exact sequence to a specific handset or function. | Unknown | **Unverified** | [samsung][samsung] | 2.txt, 3.txt, 4.txt, To Add.txt |
| `##0842##*` | Unverified compressed vibration/backlight-test spelling. The Android secret-code format and legacy test reports use different delimiters. | Unknown | **Unverified** | [guide][guide], [dial][dial] | 2.txt, 3.txt, 4.txt, To Add.txt |
| `##0842#*` | Unverified truncated vibration/backlight-test spelling; do not assume it opens the reported test. | Unknown | **Unverified** | [guide][guide], [dial][dial] | 5.txt |
| `#0842#` | Unverified shortened vibration-test sequence. The comparison factory list documents a different exact form. | Unknown | **Unverified** | [guide][guide], [ftl][ftl] | 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `##1575##` | Unverified compressed spelling of a GPS test/control code; exact behavior not established. | Unknown | **Unverified** | [guide][guide], [dial][dial] | 2.txt, 3.txt, 4.txt, To Add.txt |
| `##2627##` | Unverified shortened CMAS/cell-broadcast sequence; Android's documented form is a separate row. | Unknown | **Unverified** | [cmas][cmas], [dial][dial] | 2.txt, 3.txt, 4.txt, To Add.txt |
| `*#2929#` | Claimed carrier/network unlock test menu; no reliable source confirms this exact code. Network unlocking is carrier-authorized and separate from SIM PIN/PUK management. | Unknown | **Unverified** | [lock][lock] | 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `*#3588#` | Claimed engineering/QA entry on selected builds; exact receiver and function not independently identified. | Unknown | **Unverified** | [samsung][samsung] | 2.txt, 3.txt, 4.txt, To Add.txt |
| `##4636##` | Compressed rendering of the Android Testing Settings shortcut; independent AOSP documentation supports the distinct full syntax, not this spelling. | Unknown | **Unverified** | [settings][settings], [dial][dial] | 2.txt, 3.txt |
| `##7594##` | Unverified shortened spelling of a legacy shutdown-setting sequence; not established as a working Android secret code. | Unknown | **Unverified** | [ftl][ftl], [dial][dial] | 2.txt, 3.txt, 4.txt, To Add.txt |
| `*#7676#` | Registered Samsung factory-keystring sequence. Source list called it sample-management SN, but the displayed screen and serial-number behavior remain unconfirmed. | Unknown | **Firmware only** | [a56][a56], [note][note] | 1.txt, 4.txt, To Add.txt |
| `##8255##` | Compressed spelling of the retired Google Talk service-monitor shortcut; no evidence of a modern working receiver for this exact spelling. | Unknown | **Unverified** | [legacy][legacy], [dial][dial] | 2.txt, 3.txt, 4.txt, To Add.txt |
| `##8255###` | Malformed/extra-hash spelling associated with the historic Google Talk monitor; behavior not independently found. | Unknown | **Unverified** | [legacy][legacy], [dial][dial] | 5.txt |
| `*#15987#` | Exact sequence appears in a community-posted Galaxy Note20 keystring table routed to factory diagnostics; claimed LCD color test not independently established. | Unknown | **Firmware only** | [note][note] | 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `#77694#` | Claimed ADC menu but exact initial/trailing delimiters differ from the registered Samsung keystring; no independent behavior established. | Unknown | **Unverified** | [a56][a56] | 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `*#77694#*` | Unverified extra-star spelling of the reported ADC sequence. The firmware table registers a different ending. | Unknown | **Unverified** | [a56][a56] | 1.txt, 4.txt, To Add.txt |
| `*#278886#` | Claimed automatic call-answer settings; comparison report has different digits. No independently verified function for this exact string. | Unknown | **Unverified** | [tech][tech] | 2.txt, 3.txt, 4.txt, To Add.txt |
| `*#663366#` | Claimed debug switch; no matching exact keystring or independent functional report located. | Unknown | **Unverified** | [a56][a56] | 2.txt, 3.txt, 4.txt, To Add.txt |
| `*#727728#` | Samsung keystring registration exists; claimed call-reception test remains unverified from the handler mapping. | Unknown | **Firmware only** | [a56][a56] | 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `##1472365##` | Compressed legacy GPS-test spelling; exact sequence not established by authoritative Android sources. | Unknown | **Unverified** | [guide][guide], [dial][dial] | 2.txt, 3.txt, 4.txt, To Add.txt |
| `#7412365` | Incomplete alternate camera module-version spelling; no evidence of equivalence to the registered camera keystring. | Unknown | **Unverified** | [guru][guru], [a56][a56] | 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `*#7412365*#` | Unverified additional-hash variant of the factory-camera keystring; distinct syntax, unknown behavior. | Unknown | **Unverified** | [a56][a56], [guru][guru] | 5.txt |
| `#8827766#` | Unverified abbreviated Galaxy Apps debug-ON spelling; not the exact registered keystring. | Unknown | **Unverified** | [a56][a56] | 2.txt, 3.txt, 4.txt, To Add.txt |
| `#12580369#` | Unverified collapsed hardware/RF calibration version spelling; known firmware-information sequence uses additional separators. | Unknown | **Unverified** | [ftl][ftl] | 2.txt, 3.txt, 4.txt, To Add.txt |
| `*#19242022#` | Exact Samsung service keystring registered; contributor label says CDSP restriction, but meaning and associated action are not independently established. | Unknown | **Firmware only** | [a56][a56] | 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `*#26833662#` | Unverified alternate digits for advanced ServiceMode; known registered sequence differs by one digit. | Unknown | **Unverified** | [tech][tech], [a56][a56] | 2.txt, 3.txt, 4.txt |
| `#88277633#` | Unverified abbreviated Galaxy Apps debug-OFF spelling; exact registered keystring differs. | Unknown | **Unverified** | [a56][a56] | 2.txt, 3.txt, 4.txt, To Add.txt |
| `#0111*0000000#` | Unverified carrier-unlock-looking sequence with a placeholder-like numeric value; not an established unlock method. Contact the original provider. | Unknown | **Unverified** | [lock][lock] | 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `7465625638*#` | Incomplete network-personalization-looking syntax; no reliable function confirmed for this exact sequence. | Unknown | **Unverified** | [lock][lock] | 2.txt, 3.txt, 4.txt, To Add.txt |
| `+30012012732+` | Incomplete calculator factory-mode entry. Samsung documents `(+30012012732+` (including the opening parenthesis). The supplied row omits it; not a dialer code. | Unknown | **Unverified** | [knox][knox] | 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `#2732832553282#` | Malformed or shortened data-creation/dump menu string; legacy documented forms differ in separators and digits. Unknown behavior. | Unknown | **Unverified** | [tech][tech] | 2.txt, 3.txt, 4.txt, To Add.txt |
| `746562577*/27*/782*/228#` | Ambiguous slash-separated shorthand for several reported phone-lock operations, not a complete executable sequence. No verified effect. | Unknown | **Unverified** | [lock][lock] | 2.txt, 3.txt, 4.txt, To Add.txt |

[Back to Samsung code index](#samsung-code-index) · [Back to catalog navigation](#catalog-navigation)

***

## II. Manufacturer-Specific Engineering and Diagnostic Codes

> [!NOTE]
> Manufacturer entries can depend on firmware, region, carrier, and the stock dialer or Calculator app. An engineering menu is not proof of ADB enablement or authorization.

Browse: Google Pixel · ASUS · Xiaomi · OnePlus / Realme · LG · Huawei / Honor · Motorola · TCL / Alcatel / BlackBerry · Sony · Vivo · Infinix / Tecno · Other manufacturers.

### Google Pixel (Stock Android)

| Code | Researched definition / compatibility | Risk | Evidence | Sources | Import provenance |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `*#*#7287#*#*` | Google Pixel Repair Diagnostics application for hardware/function checks before or after repair; supported on Pixel 3 and later with internet access. | Test | **Documented** | [pixel][pixel] | Prior master list |
| `*#*#2845#*#*` | Claimed Pixel radio-interface-layer test; no reliable source confirms this exact Pixel code. Official diagnostics are documented separately. Do not assume a radio test is available. | Unknown | **Unverified** | [pixel][pixel] | Prior master list |
| `*#*#7465625#*#*` | Google-documented Pixel SIM-status refresh after the original carrier has already removed a SIM lock; does not independently remove a carrier lock. | Change | **Documented** | [pixelSim][pixelSim] | Web research (2026-12-29) |

### ASUS (Zenfone / ROG Phone)

| Code | Researched definition / compatibility | Risk | Evidence | Sources | Import provenance |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `.12345+=` | ASUS calculator SMMI self-test application shortcut on documented ROG/Zenfone service models; not a normal phone dialer sequence. | Test | **Documented** | [asus][asus] | Prior master list |

### Xiaomi (MIUI / HyperOS)

| Code | Researched definition / compatibility | Risk | Evidence | Sources | Import provenance |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `*#*#284#*#*` | Xiaomi MIUI developer-documented bug-report collection shortcut. Generates diagnostic logs on supported builds; Pixel attribution is not supported. | Mixed | **Documented** | [miBug][miBug] | Prior master list |
| `*#*#6484#*#*` | Xiaomi/Redmi/POCO hardware detection (CIT) interface for component and quality-control checks; supported models differ. | Test | **Documented** | [xiaomi][xiaomi] | 1.txt, 4.txt, 5.txt, To Add.txt |
| `*#*#6485#*#*` | Xiaomi battery/charging information page with firmware-dependent voltage, cycle or health fields; not a universally standardized battery-health measurement. | View | **Reported** | [battery][battery] | Prior master list |
| `*#*#86583#*#*` | Toggles Xiaomi VoLTE carrier-eligibility checking. It does not itself provision IMS service or guarantee carrier VoLTE support. | Change | **Documented** | [volte][volte] | Prior master list |
| `##6484##` | Compressed CIT spelling; Xiaomi's documentation gives the fully delimited sequence in the separate entry. | Unknown | **Unverified** | [xiaomi][xiaomi], [dial][dial] | 2.txt, 3.txt |
| `*#*#64663#*#*` | Xiaomi-documented hardware detection/CIT entry on supported phones, including POCO M5 and Mi 11 Pro; alternative to the 6484 code. | Test | **Documented** | [xiaomi][xiaomi], [poco][poco] | Web research (2026-12-29) |
| `*#66*#` | Xiaomi support documents this alternate hardware detection shortcut on some models; exact star placement matters. | Test | **Documented** | [xiaomi][xiaomi] | Web research (2026-12-29) |
| `*#*#869434#*#*` | Xiaomi-documented Wi-Fi calling/VoWiFi control shortcut on supported builds, including Redmi Note 9T. May change availability of Wi-Fi calling settings; carrier provisioning is still required. | Change | **Documented** | [miWifi][miWifi] | Web research (2026-12-29) |

### OnePlus / Realme

| Code | Researched definition / compatibility | Risk | Evidence | Sources | Import provenance |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `*#808#` | OnePlus factory/engineering diagnostic menu on some models. Access restrictions vary; do not assume service authorization from menu availability. | Mixed | **Reported** | [oneplus][oneplus] | Prior master list |
| `*#*#2947322243#*#*` | Reported OnePlus internal-storage wipe command. Device/OS applicability and potential confirmation are not established; treat as destructive. | Destructive | **Reported** | [oneplus][oneplus] | Prior master list |
| `##2346579##` | Unverified shortened OnePlus diagnostic-looking code; no credible independent evidence establishes specific functionality. | Unknown | **Unverified** | [oneplus][oneplus], [dial][dial] | 2.txt, 3.txt |
| `*#*#2346579#*#*` | Claimed OnePlus diagnostic/engineering shortcut; exact code not substantiated by reliable public documentation. | Unknown | **Unverified** | [oneplus][oneplus] | 1.txt, 4.txt, 5.txt, To Add.txt |
| `*#800#` | Reported OnePlus/OPPO feedback and diagnostic log collection tool; regional restrictions apply. Logs and screen recordings can contain personal information. | Mixed | **Reported** | [opFeedback][opFeedback], [oneFeedback][oneFeedback] | Web research (2026-12-29) |
| `*#6776#` | Reported detailed software version readout on OnePlus phones (including OnePlus 12); may show build and region identifiers. | View | **Reported** | [oneCodes][oneCodes], [oneVersion][oneVersion] | Web research (2026-12-29) |
| `*#888#` | Reported OnePlus PCB/hardware version or serial information screen; may display device identifiers. | View | **Reported** | [oneCodes][oneCodes], [diagnose][diagnose] | Web research (2026-12-29) |

### LG

| Code | Researched definition / compatibility | Risk | Evidence | Sources | Import provenance |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `3845#*\[Model No.]#` | Model-dependent LG service-menu template. A service manual confirms this pattern for the E405; replace the placeholder only with model-specific verified documentation. | Mixed | **Documented** | [lg][lg] | Prior master list |
| `*#*#372733#*#*` | Claimed LG factory quality-check menu; exact sequence not established by located LG service documentation. | Unknown | **Unverified** | [lg][lg] | Prior master list |

### Huawei / Honor

| Code | Researched definition / compatibility | Risk | Evidence | Sources | Import provenance |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `*#*#2846579#*#*` | Huawei ProjectMenu/background settings for maintenance and diagnostics, including AP logging on supported firmware. Not an ADB enable command. | Mixed | **Documented** | [huawei][huawei], [huaweiCommunity][huaweiCommunity] | 1.txt, 4.txt, 5.txt, To Add.txt |
| `##2345##` | Compressed HONOR diagnostic-looking spelling; exact sequence not confirmed. Official Smart Diagnosis is a separate supported tool. | Unknown | **Unverified** | [honorOfficial][honorOfficial], [dial][dial] | 2.txt, 3.txt |
| `*#*#2345#*#*` | Reported HONOR diagnostic shortcut in repair lists; no authoritative exact syntax or behavior established. | Unknown | **Unverified** | [honor][honor], [honorOfficial][honorOfficial] | 1.txt, 4.txt, 5.txt, To Add.txt |
| `##2846579##` | Compressed Huawei ProjectMenu spelling reported by a secondary compilation; OEM documentation uses the fully delimited separate entry. | Unknown | **Unverified** | [huawei][huawei], [cash][cash] | 2.txt, 3.txt |

### Motorola

| Code | Researched definition / compatibility | Risk | Evidence | Sources | Import provenance |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `*#*#2486#*#*` | Motorola CQA factory test suite on documented supported models; service manual confirms access for hardware/function checks. | Test | **Documented** | [moto][moto] | 1.txt, 4.txt, 5.txt, To Add.txt |
| `##3424#` | Reported legacy diagnostic-mode command; HTC documents a different DIAG syntax, and Motorola-specific applicability is not established. | Mixed | **Reported** | [redmond][redmond], [htc][htc] | Prior master list |
| `##2486##` | Unverified compressed Motorola CQA spelling; service manual documents the fully delimited separate entry. | Unknown | **Unverified** | [moto][moto], [dial][dial] | 2.txt, 3.txt |

### TCL / Alcatel / BlackBerry (TCL-made Android Phones)

| Code | Researched definition / compatibility | Risk | Evidence | Sources | Import provenance |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `*#2886#` | Alcatel/TCL service-manual MMI hardware test interface; also reported on BlackBerry KEYone. Scope varies by model. | Test | **Documented** | [alcatel][alcatel], [blackberry][blackberry] | 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `*#*#2886#*#*` | Unverified wrapped variant of TCL/BlackBerry test code; model-specific evidence supports the shorter, distinct sequence. | Unknown | **Unverified** | [alcatel][alcatel], [blackberry][blackberry] | Prior master list |

### Sony

| Code | Researched definition / compatibility | Risk | Evidence | Sources | Import provenance |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `*#*#737378423#*#*` | Likely transcription error; the documented older Xperia SERVICE shortcut is *#*#7378423#*#*, with service info, tests and settings. Supplied digits differ. | Unknown | **Unverified** | [sony][sony] | 1.txt, 4.txt, 5.txt, To Add.txt |
| `##737378423##` | Compressed and likely mistyped Xperia service-menu code; source confirms different digits and delimiters. Not established as executable. | Unknown | **Unverified** | [sony][sony], [dial][dial] | 2.txt, 3.txt |
| `*#*#7378423#*#*` | Sony Xperia Z1 service-test manual identifies this exact service-menu entry. Supported older Xperia devices may expose status, component tests and calibration/settings options. | Mixed | **Documented** | [sonyManual][sonyManual], [sony][sony] | Web research (2026-12-29) |

### HTC

Vendor-documented self-tests on supported HTC Android devices.

| Code | Researched definition / compatibility | Risk | Evidence | Sources | Import provenance |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `*#*#3424#*#*` | HTC-documented self-diagnostic tool for hardware checks such as audio, backlight, touchscreen and sensors; supported models include HTC 10 and U12 life. | Test | **Documented** | [htc][htc] | Web research (2026-12-29) |

### Vivo

| Code | Researched definition / compatibility | Risk | Evidence | Sources | Import provenance |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `##225##` | Compressed calendar-information spelling in some secondary lists; exact dialer interpretation unverified. | Unknown | **Unverified** | [calendar][calendar], [cash][cash] | 2.txt, 3.txt |
| `*#*#225#*#*` | Calendar diagnostics on supported Android/GMS devices, displaying event/calendar counts; not Vivo-specific and unrelated to ADB enablement. | View | **Reported** | [calendar][calendar], [fcm][fcm] | 1.txt, 4.txt, 5.txt, To Add.txt |
| `*#558#` | Reported vivo/iQOO outgoing-quality-control (OQC) hardware test menu; available checks and firmware restrictions vary. | Test | **Reported** | [vivoCodes][vivoCodes], [vivoCommunity][vivoCommunity] | Web research (2026-12-29) |

### Infinix / Tecno

| Code | Researched definition / compatibility | Risk | Evidence | Sources | Import provenance |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `##49##` | Claimed compressed Infinix/Tecno engineering shortcut; no dependable exact-format documentation found. | Unknown | **Unverified** | [infinix][infinix], [dial][dial] | 2.txt, 3.txt |
| `*#85#` | Claimed Infinix/Tecno engineering shortcut; exact handler and model compatibility not independently confirmed. | Unknown | **Unverified** | [infinix][infinix] | 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `*#*#49#*#*` | Claimed Infinix/Tecno engineering shortcut; no reliable independent exact-sequence verification. Not evidence of ADB enablement. | Unknown | **Unverified** | [infinix][infinix] | 1.txt, 4.txt, 5.txt, To Add.txt |

### Other Manufacturers (Misc.)

| Code | Researched definition / compatibility | Risk | Evidence | Sources | Import provenance |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `*#899#` | OPPO factory EngineerMode/after-sales diagnostic interface, also reported on some related Realme/OnePlus models; access varies. | Mixed | **Reported** | [oppo][oppo], [oneplus][oneplus] | 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt |
| `*983*3641#` | ZTE C230 CDMA service-manual hardware functional-test entry, covering screen, audio, vibration and other basic checks. Not established on modern Android ZTE models. | Test | **Documented** | [zte][zte] | Prior master list |

***

### Google Fi (legacy service codes)

Historically reported app-specific service commands; not standard network MMI codes. Current availability is not established.

| Code | Researched definition / compatibility | Risk | Evidence | Sources | Import provenance |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `*#*#344636#*#*` | Historically reported Project Fi network-information shortcut; app and carrier support may have changed since the original report. | View | **Reported** | [fi][fi] | Web research (2026-12-29) |
| `*#*#34963#*#*` | Historically reported Project Fi activation/connection repair shortcut. May temporarily interrupt cellular service; use only under carrier guidance and do not assume modern support. | Change | **Reported** | [fi][fi] | Web research (2026-12-29) |

## III. Network Supplementary Service (MMI) Codes

These requests depend on carrier implementation, subscriptions and network support. They are not hidden Android engineering menus.

| Code | Researched definition / compatibility | Risk | Evidence | Sources | Import provenance |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `*#21#` | Interrogates unconditional call forwarding to learn whether the network forwards all incoming calls. | View | **Documented** | [std][std], [gsm][gsm], [ims][ims] | 1.txt, 2.txt, 3.txt, 4.txt, To Add.txt |
| `*#62#` | Interrogates call-forwarding-on-unreachable, e.g. when the handset is off or has no network service. | View | **Documented** | [std][std], [gsm][gsm], [ims][ims] | 1.txt, 2.txt, 3.txt, 4.txt, To Add.txt |
| `*43#` | Requests activation of network call waiting on supported subscriptions. | Change | **Documented** | [std][std], [gsm][gsm], [ims][ims] | Prior master list |
| `#43#` | Requests deactivation of call waiting on supported subscriptions. | Change | **Documented** | [std][std], [gsm][gsm], [ims][ims] | 2.txt, 3.txt, 4.txt, To Add.txt |
| `#31#` | CLIR standalone deactivation requests number presentation when supported; as a prefix before a destination number it requests restriction for that single call. Carrier rules apply. | Change | **Documented** | [std][std], [gsm][gsm] | 2.txt, 3.txt, 4.txt, To Add.txt |
| `*31#` | CLIR standalone activation requests restricted number presentation when supported; as a prefix before a destination number it requests presentation for that single call. Carrier rules apply. | Change | **Documented** | [std][std], [gsm][gsm] | 2.txt, 3.txt, 4.txt, To Add.txt |
| `##004#` | Erases registered conditional forwarding settings (busy, unanswered, unreachable); may disrupt voicemail forwarding. | Change | **Documented** | [std][std], [gsm][gsm], [ims][ims] | 2.txt, 3.txt, 4.txt, To Add.txt |
| `#004#` | Disables conditional forwarding without necessarily erasing registered forwarding destinations; may affect voicemail. | Change | **Documented** | [std][std], [gsm][gsm], [ims][ims] | 2.txt, 3.txt, 4.txt, To Add.txt |
| `*#004#` | Interrogates combined conditional forwarding status; network implementation may reject aggregate queries. | View | **Documented** | [std][std], [gsm][gsm], [ims][ims] | 2.txt, 3.txt, 4.txt, To Add.txt |
| `*#43#` | Interrogates network call-waiting status; unlike activation or deactivation, it does not request a settings change. | View | **Documented** | [std][std], [gsm][gsm], [ims][ims] | 2.txt, 3.txt, 4.txt, To Add.txt |
| `*#61#` | Interrogates no-reply call forwarding and any reported forwarding destination or delay. | View | **Documented** | [std][std], [gsm][gsm], [ims][ims] | Web research (2026-12-29) |
| `*#67#` | Interrogates call forwarding when busy; not the North American single-call caller-ID prefix *67. | View | **Documented** | [std][std], [gsm][gsm], [ims][ims] | Web research (2026-12-29) |
| `*#002#` | Interrogates all call-forwarding categories where aggregate queries are supported. | View | **Documented** | [std][std], [gsm][gsm], [ims][ims] | Web research (2026-12-29) |
| `*#30#` | Interrogates calling line identification presentation (CLIP) service status on supported networks. | View | **Documented** | [std][std], [gsm][gsm] | Web research (2026-12-29) |
| `*#31#` | Interrogates calling line identification restriction (CLIR) status; does not change the caller-ID setting. | View | **Documented** | [std][std], [gsm][gsm], [ims][ims] | Web research (2026-12-29) |
| `*#33#` | Interrogates barring of outgoing calls, subject to subscription/carrier support. | View | **Documented** | [std][std], [gsm][gsm] | Web research (2026-12-29) |
| `*#331#` | Interrogates barring of outgoing international calls. | View | **Documented** | [std][std], [gsm][gsm] | Web research (2026-12-29) |
| `*#332#` | Interrogates barring of outgoing international calls except those to the home country. | View | **Documented** | [std][std], [gsm][gsm] | Web research (2026-12-29) |
| `*#35#` | Interrogates incoming call barring status. | View | **Documented** | [std][std], [gsm][gsm] | Web research (2026-12-29) |
| `*#351#` | Interrogates barring of incoming calls while roaming. | View | **Documented** | [std][std], [gsm][gsm] | Web research (2026-12-29) |
| `##21#` | Erases unconditional forwarding settings; supported by T-Mobile US and standardized MMI syntax. | Change | **Documented** | [std][std], [gsm][gsm], [tmo][tmo] | Web research (2026-12-29) |
| `##61#` | Erases no-reply forwarding registration; may stop voicemail forwarding. | Change | **Documented** | [std][std], [gsm][gsm], [tmo][tmo] | Web research (2026-12-29) |
| `##62#` | Erases unreachable forwarding registration; may stop voicemail forwarding. | Change | **Documented** | [std][std], [gsm][gsm], [tmo][tmo] | Web research (2026-12-29) |
| `##67#` | Erases busy forwarding registration; may stop voicemail forwarding. | Change | **Documented** | [std][std], [gsm][gsm], [tmo][tmo] | Web research (2026-12-29) |
| `##002#` | Erases all call-forwarding registrations on supporting networks; may disrupt voicemail and deliberate forwarding arrangements. | Change | **Documented** | [std][std], [gsm][gsm], [ims][ims] | Web research (2026-12-29) |

### Carrier-specific test calls

Carrier service short codes for test calls; implementation depends on the subscription and network.

| Code | Researched definition / compatibility | Risk | Evidence | Sources | Import provenance |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `#832` | Verizon US network test-call short code documented by the carrier. Requires compatible Verizon service and placing a call; not a local device test. | Test | **Documented** | [verizon][verizon] | Web research (2026-12-29) |


***

[Back to catalog navigation](#catalog-navigation)

## Research sources

### Reference availability review

The first automated check returned HTTP 200 for 58 of 73 URLs. A separate web review of the other 15 found the following evidence. Retrieved pages may be cached. These checks establish source availability only. They do not validate every claim or confirm device behavior.

| Follow-up result | Reference labels | Limitations |
| --- | --- | --- |
| Page retrieved (8) | [guide][guide], [ftl2][ftl2], [patent][patent], [lg][lg], [honorOfficial][honorOfficial], [alcatel][alcatel], [askvg][askvg], [sonyManual][sonyManual] | The original automated requests failed or timed out. |
| Alternate publisher URL retrieved (1) | [ccn][ccn] | The Spanish URL returned the guide PDF. The previous English path returned HTTP 403. |
| Matching indexed thread (3) | [gsmforum][gsmforum], [mcd][mcd], [blackberry][blackberry] | Direct retrieval failed. Search records confirm the thread titles and URLs. |
| Matching indexed document (2) | [uwb][uwb], [zte][zte] | The original TLS checks failed. The thesis and manual were indexed, but the cited passages remain unchecked. Do not bypass certificate warnings. |
| Thread only (1) | [note][note] | Other pages of the Note20 discussion were indexed. The cited offset returned HTTP 429. Treat claims relying solely on this page as unverified. |

### Source directory

The reference links below include primary documentation, model-specific service manuals, secondary reports and publicly posted firmware excerpts. Firmware excerpts and community reports are not manufacturer endorsements. For unverified entries, the link provides comparative evidence or background only.

- [samsung][samsung] — How Do I perform a hardware test on my Samsung Galaxy S5? – Samsung South Africa
- [ftl][ftl] — system3/factory_ftl_default.xml at main · wr3cckl3ss/system3 · GitHub
- [tech][tech] — Samsung Secret Codes List (2026) - Download PDF - Technastic
- [beebom][beebom] — Samsung Secret Codes: Complete List of Test, Diagnostic and Reset Codes (2026) – Beebom Gadgets
- [a56][a56] — Samsung A56 5G CAU disassembled and decrypted full service codes list (OneUI 8.5 July 2026 update) · GitHub
- [std][std] — TS 122 030 - V18.0.1 - Digital cellular telecommunications system (Phase 2+) (GSM); Universal Mobile Telecommunications System (UMTS); LTE; Man-Machine Interface (MMI) of the User Equipment (UE)  (3GPP TS 22.030 version 18.0.1 Release 18)
- [imei][imei] — Find your Samsung phone or tablet's IMEI, model, or serial number
- [s2][s2] — Samsung Galaxy S2 Secret Codes – CellUnlocker.net
- [guru][guru] — List of Android Secret Codes 2019 » AndroidGuru.eu
- [quick][quick] — Galaxy S5 - Quick Test Menu - iFixit Repair Guide
- [guide][guide] — Unlock Your Android Features with Secret Codes – Guidantech – Smart Gadgets, Tech Reviews & How-To Guides
- [knox][knox] — How to Collect Dumpstate Logs on Samsung Phone – Samsung Gulf
- [settings][settings] — AndroidManifest.xml - platform/packages/apps/Settings - Git at Google
- [dial][dial] — java/com/android/dialer/dialpadview/SpecialCharSequenceMgr.java - platform/packages/apps/Dialer - Git at Google
- [pdf][pdf] — Technastic, *Samsung Secret Codes List* (PDF, page 3)
- [fcm][fcm] — Secret Short Codes For Android, Explained: What They're For
- [legacy][legacy] — Working Android Secret Codes - Samsung Members
- [smart][smart] — ‫Smart view‬ – ‫Samsung MENA Community‬
- [smartold][smartold] — Smart view developer option - Samsung Members
- [note][note] — Samsung Galaxy Note20 / Note20 Ultra (Snapdragon) - Обсуждение - 4PDA
- [contrast][contrast] — Samsung SGH-2100:
- [ftl2][ftl2] — 三星手机测试指令大全，整理常用拨号指令模式解析（适用于工程调试） – ROM中国
- [cmas][cmas] — CellBroadcast  –  Android OS core topics  –  Android Open Source Project
- [lock][lock] — SIM card is asking for a PIN or network unlock code on Samsung phone – Samsung UK
- [gsmforum][gsmforum] — All SamSung Secret Code!!! - GSM-Forum
- [mcd][mcd] — Password for MCD test? - GSM-Forum
- [patent][patent] — Product validation based on simulated enhanced calling or messaging communications services in telecommunications network
- [prox][prox] — [INFORMACJA] Kod *#77692# usunięty w One UI 7 - brak dostępu do testu czujników - Samsung Community
- [ois][ois] — Dot.: KONIEC Z SAMSUNGAMI - Samsung Community
- [uwb][uwb] — S E C U R I T Y A N A LY S I S O F S A M S U N G ’ S U LT R A - W I D E B A N D E C O S Y S T E M
- [pixel][pixel] — Repair your own Pixel device - Pixel Phone Help
- [miBug][miBug] — 文档中心
- [asus][asus] — AI2401_SMMI_Function_Test_SOP_V1.0
- [xiaomi][xiaomi] — How does the phone get into hardware detection?
- [battery][battery] — Xiaomi 6485 Battery Code: How to Read MB_06 and MF_05
- [volte][volte] — Xiaomi / Redmi / Poco Phones (Connection / Call Issues) :
- [oneplus][oneplus] — List of OnePlus Secret Codes and Hidden Settings - Technastic
- [lg][lg] — Hidden Menu - LG -E405 Service Manual [Page 157] – ManualsLib
- [huawei][huawei] — Huawei developer Quick App FAQ — debug logs
- [huaweiCommunity][huaweiCommunity] — [Tips &amp; Tricks] 5 Secret Menu Codes That Unlock Hidden Features on Your HUAWEI Smartphone - HUAWEI Community
- [honorOfficial][honorOfficial] — HONOR Checkup – 19 Self-Tests to Troubleshoot Your Phone
- [honor][honor] — All Mobile Hardware Check Codes List [2026] - Secret Test Codes for Samsung, Xiaomi, Vivo, Oppo.. ~ Shri Telecom
- [cash][cash] — 35+ Must-Know Android Secret Codes To Unlock Hidden Features – Cashify Mobile Phones Blog
- [moto][moto] — Motorola edge 70  Level 2 – Service and Repair Manual
- [redmond][redmond] — Hidden Android Secret Codes For Samsung, HTC, Motorola, Sony, LG And Other Devices – Redmond Pie
- [htc][htc] — How to use the Diagnostic Tool
- [alcatel][alcatel] — Product Maintenance Steps - Alcatel A3A XL 4G Service Manual [Page 20] – ManualsLib
- [blackberry][blackberry] — Special Hardware Test Mode *#2886# (BB KeyOne) - BlackBerry Forums at CrackBerry.com
- [sony][sony] — Sony Xperia Phone - Service / Test Menu - iFixit Repair Guide
- [calendar][calendar] — The top Android secret codes that everyone should know
- [infinix][infinix] — Phone test codes for Samsung, Xiaomi, Oppo, Realme, Tecno and Infinix
- [oppo][oppo] — Oppo Secret Codes: Full List of Network, Test, Reset Codes and How to Check (2026) – Beebom Gadgets
- [zte][zte] — Microsoft Word - ZTE C230 CDMA 1X After.doc
- [gsm][gsm] — src/java/com/android/internal/telephony/gsm/GsmMmiCode.java - platform/frameworks/opt/telephony - Git at Google
- [ims][ims] — src/java/com/android/internal/telephony/imsphone/ImsPhoneMmiCode.java - platform/frameworks/opt/telephony - Git at Google

- [askvg][askvg] — AskVG — early Android secret-code report (legacy GPS and Google Talk)
- [wikigain][wikigain] — WikiGain — Samsung diagnostic and service code compilation
- [iqoo][iqoo] — iQOO Community — Android custom dialer code report
- [diagnose][diagnose] — DiagnoseMyPhone — Android dialer code reference
- [ccn][ccn] — CCN-CERT — Android security technical guide, historical check-in sequence
- [pixelSim][pixelSim] — Google Pixel Help — SIM-status refresh after carrier unlock
- [poco][poco] — Xiaomi — POCO M5 hardware detection FAQ
- [miWifi][miWifi] — Xiaomi — Redmi Note 9T Wi-Fi calling troubleshooting
- [opFeedback][opFeedback] — OPPO Community — ColorOS feedback tool
- [oneFeedback][oneFeedback] — OnePlus Community — regional feedback tool availability
- [oneCodes][oneCodes] — Beebom Gadgets — OnePlus information and diagnostic codes
- [oneVersion][oneVersion] — OnePlus Community — OnePlus 12 software-version screen report
- [sonyManual][sonyManual] — Sony Xperia Z1 Test Instructions, service-test mode (manual mirror)
- [vivoCodes][vivoCodes] — Beebom Gadgets — vivo OQC diagnosis code
- [vivoCommunity][vivoCommunity] — vivo Community — vivo/iQOO test sequences
- [fi][fi] — Google Fi Community — unofficial historical Project Fi dialer-code FAQ
- [tmo][tmo] — T-Mobile US — self-service and call-forwarding short codes
- [verizon][verizon] — Verizon US — pound and star codes, including test call

[samsung]: https://www.samsung.com/za/support/mobile-devices/how-do-i-perform-a-hardware-test-on-my-samsung-galaxy-s5/
[ftl]: https://github.com/wr3cckl3ss/system3/blob/main/factory_ftl_default.xml
[tech]: https://technastic.com/samsung-secret-codes/
[beebom]: https://gadgets.beebom.com/guides/samsung-secret-codes-list
[a56]: https://gist.github.com/oldzoomer-ru/81d6d089fb2c8de2401771054ad9e41b
[std]: https://www.etsi.org/deliver/etsi_ts/122000_122099/122030/18.00.01_60/ts_122030v180001p.pdf#page=24
[imei]: https://www.samsung.com/us/support/answer/ANS10002504/?msockid=2ed2a682b9706dfc00e2b0efb8236c0c
[s2]: https://www.cellunlocker.net/cellphonenews/2011/07/samsung-galaxy-s2-secret-codes/
[guru]: https://www.androidguru.eu/list-of-android-secret-codes-2019/
[quick]: https://www.ifixit.com/Guide/Galaxy%2BS5%2B-%2BQuick%2BTest%2BMenu/48159
[guide]: https://guidantech.com/unlock-your-android-features-with-secret-codes/
[knox]: https://www.samsung.com/ae/b2b-faqs/samsung-knox/how-do-i-collect-dumpstate-logs-from-samsung-mobile-device/?msockid=3f5d432a828e6c7e293455cb83866dfd
[settings]: https://android.googlesource.com/platform/packages/apps/Settings/%2B/refs/heads/android11-gsi/AndroidManifest.xml
[dial]: https://android.googlesource.com/platform/packages/apps/Dialer/%2B/master/java/com/android/dialer/dialpadview/SpecialCharSequenceMgr.java
[pdf]: https://technastic.com/wp-content/uploads/2020/08/Samsung-Secret-Codes-List.pdf#page=3
[fcm]: https://www.slashgear.com/1627658/secret-short-codes-explained-android-what-they-are-for/
[legacy]: https://r2.community.samsung.com/t5/Others/Working-Android-Secret-Codes/td-p/1932022
[smart]: https://community.samsung.com/ae/conversations/galaxy-s/Smart-view/r2_15215655
[smartold]: https://r2.community.samsung.com/t5/Galaxy-S/Smart-view-developer-option/td-p/14019215
[note]: https://4pda.to/forum/index.php?showtopic=1004281&st=2440
[contrast]: https://www.mined.gob.ni/biblioteca/wp-content/uploads/2025/10/Manual-de-Reparacion-de-Celulares.pdf#page=102
[ftl2]: https://www.cnroms.com/samsung-factory-ftl.html
[cmas]: https://source.android.google.cn/docs/core/ota/modular-system/cellbroadcast?hl=en
[lock]: https://www.samsung.com/uk/support/mobile-devices/i-inserted-a-new-sim-card-and-now-it-is-asking-me-for-a-pin-or-unlock-code-to-unlock-it/?msockid=1a43965ece8b681e398080a8cfa86959
[gsmforum]: https://forum.gsmhosting.com/vbb/f200/all-samsung-secret-code-550855/
[mcd]: https://forum.gsmhosting.com/vbb/f777/password-mcd-test-3078206/
[patent]: https://patents.google.com/patent/US11509704B1/en
[prox]: https://eu.community.samsung.com/t5/aplikacje-i-us%C5%82ugi/informacja-kod-77692-usuni%C4%99ty-w-one-ui-7-brak-dost%C4%99pu-do-testu/td-p/12461845
[ois]: https://eu.community.samsung.com/t5/pozosta%C5%82e-smartfony-serii-galaxy/koniec-z-samsungami/m-p/5981455
[uwb]: https://tuprints.ulb.tu-darmstadt.de/24378/1/Thesis_Martin_Heyden_Final.pdf#page=54
[pixel]: https://support.google.com/pixelphone/answer/14257407?hl=en
[miBug]: https://dev.mi.com/console/doc/detail?pId=946
[asus]: https://dlcdnets.asus.com/pub/ASUS/ZenFone/AI2401/AI2401_SMMI_Function_Test_SOP_V1.0.pdf?model=ROG+Phone+8#page=2
[xiaomi]: https://www.mi.com/uk/support/article/KA-06314/
[battery]: https://itigic.com/access-secret-menu-of-battery-cycles-on-xiaomi-mobiles/
[volte]: https://helpdesk.mobal.com/support/solutions/articles/205000042812-xiaomi-redmi-poco-phones-connection-call-issues-
[oneplus]: https://technastic.com/oneplus-secret-codes-hidden-settings/
[lg]: https://www.manualslib.com/manual/1227053/Lg-Lg-E405.html?page=157
[huawei]: https://developer.huawei.com/consumer/en/doc/quickApp-Guides/quickapp-faq-0000001129279483
[huaweiCommunity]: https://consumer.huawei.com/za/community/details/topicId-147360/
[honorOfficial]: https://iknow-dl.service.hihonor.com/ctkbfm/applet/simulator/en-us15859050/index.html
[honor]: https://www.shritelecommobilerepairing.com/2026/06/all-mobile-hardware-check-codes-list.html
[cash]: https://www.cashify.in/must-know-android-secret-codes-to-unlock-hidden-features
[moto]: https://www.replacebase.co.uk/media/wysiwyg/pdf/motorola-edge-70-Equator/XT2601-X_%28Moto_edge_70%29_Service_and_Repair_Manual_V1.0.pdf#page=161
[redmond]: https://www.redmondpie.com/hidden-android-secret-codes-for-samsung-htc-motorola-sony-lg-and-other-devices/amp/
[htc]: https://www.htc.com/mm/contact/productissue/htc/84976e25-1a41-9fad-abe7-5811b1913edf/
[alcatel]: https://www.manualslib.com/manual/1569091/Alcatel-A3a-Xl-4g.html?page=20
[blackberry]: https://forums.crackberry.com/blackberry-android-os-f456/special-hardware-test-mode-2886-bb-keyone-1141725/
[sony]: https://www.ifixit.com/Guide/Sony%2BXperia%2BPhone%2B-%2BService%2B-%2BTest%2BMenu/24223
[calendar]: https://tech.yahoo.com/phones/articles/top-android-secret-codes-everyone-131410375.html
[infinix]: https://usergc101.github.io/guide/phone-test-codes.html
[oppo]: https://gadgets.beebom.com/guides/oppo-secret-check-codes
[zte]: https://www.ubuntusway.com/Service%20Manuals/ZTE/C230/C230.pdf#page=5
[gsm]: https://android.googlesource.com/platform/frameworks/opt/telephony/%2B/master/src/java/com/android/internal/telephony/gsm/GsmMmiCode.java
[ims]: https://android.googlesource.com/platform/frameworks/opt/telephony/%2B/master/src/java/com/android/internal/telephony/imsphone/ImsPhoneMmiCode.java
[askvg]: https://www.askvg.com/google-android-hidden-secret-codes/
[wikigain]: https://www.wikigain.com/wp-content/uploads/2022/11/Samsung-Secret-Codes.pdf#page=3
[iqoo]: https://community.iqoo.com/in/thread/14692
[diagnose]: https://www.diagnosemyphone.com/secret-codes/android
[ccn]: https://www.ccn-cert.cni.es/es/pdf/guias/series-ccn-stic/guias-de-acceso-publico-ccn-stic/11-ccn-stic-453-seguridad-en-android/file.html#page=11
[pixelSim]: https://support.google.com/pixelphone/answer/7107188?hl=en
[poco]: https://www.mi.com/global/support/faq/details/KA-11604/
[miWifi]: https://www.mi.com/pk/support/faq/details/KA-92746/
[opFeedback]: https://community.oppo.com/thread/2025633407572115457
[oneFeedback]: https://community.oneplus.com/thread/2247029004051677186
[oneCodes]: https://gadgets.beebom.com/guides/oneplus-secret-codes-list
[oneVersion]: https://community.oneplus.com/thread/1733980920295194629
[sonyManual]: https://www.manualslib.com/manual/2458229/Sony-Xperia-Z1.html?page=8
[vivoCodes]: https://gadgets.beebom.com/guides/vivo-phone-check-codes-list
[vivoCommunity]: https://bbs.vivo.com.cn/newbbs/thread/37736409
[fi]: https://support.google.com/fi/thread/213718/unofficial-faqs-project-fi-dialer-codes?hl=en
[tmo]: https://www.t-mobile.com/support/plans-features/self-service-short-codes/
[verizon]: https://www.verizon.com/support/pound-star-codes/
