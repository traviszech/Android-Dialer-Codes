# Device observation — Galaxy S21 Ultra (SM-G998U)

**Test date:** 2026-12-29 (UTC) · **Android:** 15 · **Build:** `AP3A.240905.015.A2.G998USQSJHZB1`

Source: maintainer-provided [receiver research CSV](SM-G998U_Android15_G998USQSJHZB1_2026-12-29.csv), obtained using `tools/research_secretcodes.py --check-receivers` over authorized wireless ADB. Package-manager receiver resolution only; no code was dialed, no broadcast was dispatched, and no function was verified. The CSV includes the original research hypotheses, not new claims of functionality.

## Coverage

| Metric | Count |
| --- | ---: |
| Unique numeric candidates | 128 |
| Package/code records | 129 |
| Unique candidates with matching receiver | 124 |
| Matching package/code records | 125 |
| Not resolved | 4 |
| Query errors | 0 |
| Distinct receiver components | 30 |
| Modern Android action: unique candidates | 2 |
| Legacy Android action: unique candidates | 10 |
| Samsung action: unique candidates | 115 |

Action counts overlap: three candidates resolved through both legacy and Samsung actions. One candidate has two reported packages. The baseline two-action run had 12 matching candidates; adding the Samsung action brought coverage to 124/128. These counts establish **resolution**, not exact-filter registration or successful dialer behavior.

## Subsystems (inferred from package and component names)

| Subsystem | Unique matched candidate codes | Matched package records |
| --- | ---: | ---: |
| Factory keystrings | 43 | 43 |
| Radio service | 34 | 34 |
| Protected factory tests | 9 | 9 |
| Bluetooth | 5 | 5 |
| Google Play services | 5 | 5 |
| Service mode | 5 | 5 |
| Hardware module tests | 3 | 3 |
| Carrier Wi-Fi | 2 | 2 |
| Carrier preconfiguration | 2 | 2 |
| Device management | 2 | 2 |
| IMS settings | 2 | 2 |
| S Pen | 2 | 2 |
| Telephony UI | 2 | 2 |
| CSC configuration | 1 | 1 |
| Carrier customization | 1 | 1 |
| Carrier installer | 1 | 1 |
| Factory automation | 1 | 1 |
| Factory camera | 1 | 1 |
| Firmware update service | 1 | 1 |
| OEM hidden menu | 1 | 1 |
| Telecom | 1 | 1 |
| eSIM | 1 | 1 |

Subsystem counts are not additive across unique codes because a code can match multiple packages.

## Receiver components

| Subsystem | Receiver | Distinct codes | Resolved action(s) |
| --- | --- | ---: | --- |
| Factory keystrings | `com.sec.android.app.factorykeystring/com.sec.android.app.entry.FactoryKeyStringBroadcastReceiver` | 36 | Samsung |
| Radio service | `com.sec.android.RilServiceModeApp/.SecKeyStringBroadcastReceiver` | 34 | Samsung |
| Protected factory tests | `com.sec.facatfunction/.entry.ProtectedFactoryTestBroadcastReceiver` | 9 | Samsung |
| Bluetooth | `com.sec.android.app.bluetoothagent/.BluetoothKeystringBroadcastReceiver` | 5 | Samsung |
| Service mode | `com.sec.android.app.servicemodeapp/.ServiceModeAppBroadcastReceiver` | 5 | Samsung |
| Google Play services | `com.google.android.gms/.chimera.GmsIntentOperationService$SecretCodeReceiver` | 4 | legacy |
| Factory keystrings | `com.sec.android.app.factorykeystring/com.sec.android.app.version.Version_Receiver` | 3 | Samsung |
| Hardware module tests | `com.sec.android.app.hwmoduletest/.activity.HwModuleTestBroadcastReceiver` | 3 | Samsung |
| Carrier Wi-Fi | `com.google.android.apps.carrier.carrierwifi/.CarrierWifiReceiver` | 2 | modern |
| Telephony UI | `com.samsung.android.app.telephonyui/.netsettings.ui.keystringreceiver.KeyStringReceiver` | 2 | Samsung |
| Carrier preconfiguration | `com.samsung.android.cidmanager/.receiver.PreconfigReceiver` | 2 | Samsung |
| S Pen | `com.samsung.android.service.aircommand/.ui.verification.BleSpenVerificationKeyStringReceiver` | 2 | Samsung |
| Telecom | `com.android.server.telecom/com.samsung.server.telecom.advancedcall.hwtest.SamsungSecretCodeBroadcastReceiver` | 1 | Samsung |
| Google Play services | `com.google.android.gms/.auth.authzen.cryptauth.DialerSecretCodeReceiver` | 1 | legacy |
| IMS settings | `com.samsung.advp.imssettings/.CmccVoLTEEnableReceiver` | 1 | legacy |
| IMS settings | `com.samsung.advp.imssettings/.SecretCodeReceiver` | 1 | Samsung |
| eSIM | `com.samsung.android.app.esimkeystring/.KeyStringReceiver` | 1 | Samsung |
| Carrier customization | `com.samsung.android.app.omcagent/.HiddenMenuReceiver` | 1 | Samsung |
| Device management | `com.samsung.sdm/com.samsung.syncmlservice.hiddenmenu.HiddenMenuBroadcastReceiver` | 1 | legacy |
| CSC configuration | `com.samsung.sec.android.application.csc/.CscReceiver` | 1 | Samsung |
| Factory keystrings | `com.sec.android.app.factorykeystring/com.sec.android.app.brightness.BrightnessReceiver` | 1 | Samsung |
| Factory keystrings | `com.sec.android.app.factorykeystring/com.sec.android.app.phoneutil.PhoneUtilReceiver` | 1 | Samsung |
| Factory keystrings | `com.sec.android.app.factorykeystring/com.sec.android.app.serial_number_label_Indicator.MainLabelBroadcastReceiver` | 1 | Samsung |
| Factory keystrings | `com.sec.android.app.factorykeystring/com.sec.android.app.shutdown.ShutdownSettingBroadcastReceiver` | 1 | Samsung |
| Factory automation | `com.sec.automation/.UltraKeyStringBroadcastReceiver` | 1 | Samsung |
| Factory camera | `com.sec.factory.camera/com.sec.android.app.camera.CameraBroadcastReceiver` | 1 | legacy, Samsung |
| OEM hidden menu | `com.sec.hiddenmenu/.HiddenmenuBroadcastReceiver` | 1 | Samsung |
| Device management | `com.sec.omadmspr/.sdm.DMSecuredReceiver` | 1 | Samsung |
| Carrier installer | `com.sprint.w.installer/.receiver.AppListener` | 1 | legacy, Samsung |
| Firmware update service | `com.wssyncmldm/com.idm.fotaagent.receiver.SecretCodeReceiver` | 1 | legacy, Samsung |

## Priority for further research

The three candidates resolving to the factory version receiver are the first candidates to investigate for read-only behavior. The component name is a research clue, not approval to enter the code.

| Candidate | Current evidence | Review status |
| --- | --- | --- |
| `*#*#0000#*#*` | Device-observed version receiver | Function unverified; hold for exact handler review |
| `*#*#278837#*#*` | Device-observed version receiver | Function unverified; hold for exact handler review |
| `*#*#4943#*#*` | Device-observed version receiver | Function unverified; hold for exact handler review |

Older firmware extraction reports also list the numeric hosts for two of these candidates ([2014 firmware discussion](https://forum.earlybird.club/threads/metropcs-cdma-na1-update-files.827094/page-2)), but do not establish the actions performed by this Android 15 build.

Radio/service, IMS, eSIM, carrier configuration, shutdown, brightness, update, protected factory, logging, and other unassessed receivers remain on hold. Do not treat matching receiver names as proof of safety. The automation allowlist and known-code index are unchanged.

## Unresolved framework candidates

- `*#*#823240#*#*` — `android`; not resolved by the three package-manager queries.
- `*#*#823241#*#*` — `android`; not resolved by the three package-manager queries.
- `*#*#826275#*#*` — `android`; not resolved by the three package-manager queries.
- `*#*#828282#*#*` — `android`; not resolved by the three package-manager queries.

The unresolved status does not establish nonexistence or nonfunctionality. Android's shell visibility, receiver type, OEM implementation, and action/filter differences can affect query results.

## Provenance

Original CSV SHA-256: `1eebd52d1d22ef624bedc55badd9af3682b4bed94a7cf2c866e995641e11b23e`.
Original UTC observation interval: 2026-12-29T14:09:58.337409+00:00 to 2026-12-29T14:10:47.254355+00:00.
This observation is separate from the master catalog so the remaining unknown candidates stay available for further research. No IMEI, hardware serial, wireless ADB endpoint, or result-screen content is present in the supplied CSV.
