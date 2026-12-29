# 📱 Android Secret Codes (MMI/USSD/Dialer Codes) Master List

A categorized, deduplicated reference of Android dialer sequences, MMI (Man-Machine Interface), USSD, manufacturer-specific diagnostics, hidden menus, and testing tools. Entries are reported by the original list and subsequently contributed source files; device-level behavior has not been independently verified.

***

## 🤝 CONTRIBUTIONS & ATTRIBUTION

If you are aware of an Android secret code for any manufacturer that is not included in this list, please contact the original author.

* **Author:** Travis L. Zech
* **Email:** traviszech@hotmail.com
* **GitHub Repository:** [https://github.com/traviszech/Android-Dialer-Codes](https://github.com/traviszech/Android-Dialer-Codes)

### License and Attribution

This list is provided under the **Creative Commons Attribution 4.0 International (CC BY 4.0) License**.

**Original Source Credit:** Travis L. Zech

### ⚠️ CRITICAL WARNINGS & DISCLAIMER

#### Code Syntax Variations

**IMPORTANT:** Due to manufacturer, dialer, firmware and carrier variations, some codes may not work as listed. Historically reported syntax patterns include `*#XXXX#`, `*#*#XXXX#*#*`, and `##XXXX##`. These patterns are not automatically interchangeable. Distinct spellings are listed separately to preserve the source data; some may be incomplete or erroneous. Do not experiment with unknown or destructive syntax. Some sequences execute immediately; others require pressing Call.

#### ⚖️ LIABILITY AND INDEMNITY DISCLAIMER

**THIS LIST IS PROVIDED "AS IS," WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHOR, CONTRIBUTORS, OR COPYRIGHT HOLDER BE LIABLE FOR ANY CLAIM, DAMAGES, OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF, OR IN CONNECTION WITH THE USE OF THIS LIST OR THE CODES CONTAINED WITHIN.**

* **No Legal Advice:** This list and its associated documentation are for **educational, informational, and experimental purposes only**. It does not constitute, and should not be relied upon as, professional advice (legal, technical, financial, or otherwise).
* **Assumption of Risk:** By using any code from this list, the user **voluntarily assumes all risks** associated with such use, including, but not limited to, data loss, device malfunction, voiding of warranties, and potential legal complications arising from misuse.

***

## Merge and verification notes

- 155 unique code strings/templates: 59 from the prior repository master list and 130 from the six supplied files, with 34 exact overlaps. The original repository included three repeated entries; every code now has one row.
- Imported source filenames refer to the user's supplied text files (`1.txt` through `5.txt` and `To Add.txt`); they are provenance labels, not additional repository files.
- A reported engineering menu is not proof that ADB can be enabled through it. Use authorized device-service workflows only.
- Sources mention stock dialer, carrier restrictions, Samsung Auto Blocker, and Galaxy S21 family / One UI version differences. Individual compatibility remains unverified.
- Alternate or conflicting descriptions are retained in the Notes column as reported claims, not confirmed behavior. Codes marked DANGEROUS may wipe data or affect configuration without a confirmation prompt.
- Additional contributor contact in the supplied list: traviszech@gmail.com; https://github.com/traviszech.

***

## I. Samsung / General Android Codes

| Code | Function | Category | Notes |
| :--- | :--- | :--- | :--- |
| `*#0*#` | **General Test Mode** (LCD, Sensor, Touch, Speaker, etc.) | Hardware/System Diagnostics | Primary comprehensive test menu. Imported description: General hardware diagnostics: display, vibration, receiver, speakers, camera, touch, sensors and RGB tests. Imported sources: 1.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `*#0011#` | Serving Cell Info / Service Mode Tests | Network/Service Menu | Detailed signal and network status. Imported description: Service Mode (Main Menu) Shows detailed Serving Cell Information (Signal strength, RSRP, RSRQ, band information, CA status, etc.) for network analysis. Imported sources: 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `*#0228#` | **Battery Status** (Voltage, Temp, Calibration Info) | Power/Diagnostics | Provides health and technical battery data. Imported description: Battery Status & Info Displays battery statistics, including real-time voltage, temperature, internal battery state, and may access a quick-start calibration menu (use with caution). Imported sources: 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `*#06#` | Show **IMEI Number(s)** (International Mobile Equipment Identity) | Universal Info | Universal code to retrieve your unique device ID. Imported description: Show IMEI, MEID, and Serial Number Displays the device's International Mobile Equipment Identity (IMEI) number(s), MEID, and serial number. Imported sources: 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `*#0808#` | USB Configuration Settings (MTP, ADB, Modem) | Configuration | Changes how the device connects to a PC. Imported description: USB Configuration Menu Accesses a hidden menu to change USB connectivity settings (MTP, PTP, RNDIS, Mass Storage) and debug logging. Imported sources: 5.txt. |
| `*#1234#` | Show PDA / Firmware Version (AP, CP, CSC) | Firmware/Info | Displays the main software, phone, and region code versions. Imported description: View Software Version Displays the device's firmware details, including PDA (AP/Application Processor), CSC (Country Specific Code), and CP (Modem/Baseband) versions. Imported sources: 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `*#12580*369#` | Detailed Software/Hardware Version + RF CAL date | Firmware/Info | Shows internal hardware revision and calibration details. Imported description: Detailed hardware/software versions and RF calibration date. Imported sources: 1.txt, 4.txt, 5.txt, To Add.txt. |
| `*#197328640#` | Service Mode Tests (Main) | Service Menu | Access to the main service test index. Imported description: Service Mode (Main Root) The main entry point to the deepest Service and Engineering menus for diagnostics and settings modification. Imported sources: 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `*#2663#` | Device Firmware (TSP/Touch, Bootloader, etc.) | Firmware/Update | Displays and manages hardware component firmware. Imported description: Device Firmware (TSP/TSK) Displays or allows updating of the TouchScreen Panel (TSP) firmware and other embedded hardware firmware. Imported sources: 1.txt, 4.txt, 5.txt, To Add.txt. |
| `*#34971539#` | Camera Firmware Version and Settings | Firmware/Update | Detailed information about the camera modules. Imported description: Camera Firmware Menu Accesses the menu to check or update the Camera Firmware version and related settings. Imported sources: 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `*#44336#` | Builds Date, Changelist, Time Info | Firmware/Info | Shows compilation details of the current build. Imported description: Software Version Info Displays detailed software build information, including the Build Date, Changelist Number, and Build Time. Imported sources: 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `*#7353#` | Quick Test Menu (Alternate #0#) | Hardware/System Diagnostics | Faster access to common component tests. Imported description: Quick Test Menu Accesses a quick list of 12 common tests for device functionality, sometimes used as an alternative to *#0*#. Imported sources: 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `*#9090#` | Diagnostic Configuration / Service Menu | Debugging/Configuration | Advanced configuration for engineers. Imported description: Diagnostic Configuration Accesses the Diagnostic Configuration menu, mainly for logging and debugging system services. Imported sources: 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `*#9900#` | **SysDump** (Access Debug Logs, Cache Clean) | Debugging | Allows deletion of system logs and dumps. Imported description: System Dump Mode (SysDump) Opens the System Dump menu for collecting system logs, dumping state files, cleaning temporary files, and other debugging tasks. Imported sources: 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `*2767*3855#` | **Full Factory Reset** (Immediate Wipe) | **DANGEROUS / Reset** | Performs an immediate, irreversible full wipe and firmware reinstall. Existing report is unverified; do not assume a confirmation prompt will appear. |
| `*#*#4636#*#*` | Phone Information / Testing Menu (Usage Stats, Battery, Network) | Universal Diagnostics | Standard Android hidden menu. Imported description: Android testing/phone information menu (Lenovo also listed); battery, usage statistics and network information reported. ADB enablement not established. Imported sources: 1.txt, 4.txt, 5.txt, To Add.txt. |
| `*#*#7780#*#*` | Factory Soft Reset (with Confirmation) | Reset | Initiates a factory data reset with a prompt for confirmation. Existing report is unverified; do not assume a confirmation prompt will appear. |
| `#0#` | Testing: display, vibration, speaker, cam (Alt) | Hardware/System Diagnostics | Imported description: General hardware diagnostics: display, vibration, receiver, speakers, camera, touch, sensors and RGB tests. Imported sources: 2.txt, 5.txt, To Add.txt. |
| `*#0283#` | Audio Loopback Test | Hardware/System Diagnostics | Imported description: Audio Loopback Test Initiates a menu to test the audio path (speaker, microphone) and packet loopback control for diagnosing sound hardware. Imported sources: 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `*#0289#` | Melody Test Mode | Hardware/System Diagnostics |  |
| `*#0673#` | Audio Test Mode | Hardware/System Diagnostics |  |
| `*#07#` | SAR (Radiation) Information; Regulatory Labels (SAR, etc.) | Universal Info | Displays compliance and regulatory information. Also listed in the original ASUS (Zenfone / ROG Phone) section(s). Imported description: SAR (Radiation) Info Displays the Specific Absorption Rate (SAR) value for the device, required for compliance. Imported sources: 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. Also reported for ASUS regulatory labels. |
| `*#1575#` | Full GPS Test Settings | Location/Diagnostics |  |
| `*#232331#` | Bluetooth Test Mode | Hardware/System Diagnostics | Imported description: Bluetooth Test Mode Initiates the test menu for the device's Bluetooth radio and connectivity. Imported sources: 5.txt. |
| `*#232337#` | Display Bluetooth Device Address | Universal Info |  |
| `*#232338#` | Display WLAN MAC Address | Universal Info | Imported description: WLAN MAC Address Displays the Wi-Fi MAC Address and other related network details. Imported sources: 5.txt. |
| `*#232339#` | WLAN Test Mode | Hardware/System Diagnostics | Imported description: WLAN Test Mode Initiates the test menu for the device's WLAN (Wi-Fi) radio. Imported sources: 5.txt. |
| `*#301279#` | HSDPA/HSUPA (3G Data) Control Menu | Network/Configuration |  |
| `*#3264#` | RAM Version Check | Universal Info | Imported description: RAM Version Check Displays the version information and status of the device's RAM (Random Access Memory). Imported sources: 5.txt. |
| `*#*#426#*#*` | FCM Diagnostics / Google Play Services Info; FCM Diagnostics / Google Play Services | Debugging | Shows Firebase Cloud Messaging status. Also listed in the original Google Pixel (Stock Android) section(s). Also reported for Google Pixel. |
| `*#*#0842#*#*` | Vibration and Backlight Test | Hardware/System Diagnostics |  |
| `*#*#2664#*#*` | Touch Screen Test | Hardware/System Diagnostics |  |
| `#00rtsp00` | Smart View Debug Menu — reported One UI 5.1 and newer. | Debugging | Imported sources: 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `#00sv00` | Smart View Debug Menu — reported One UI 4.x/5.0. | Debugging | Imported sources: 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `*#06#*` | Display IMEI; some devices may also show MEID or serial number. Alternate syntax as supplied; unverified. | Info / Other | Imported sources: 1.txt, 4.txt, To Add.txt. |
| `*#73#` | Service Modes Master Menu? | Engineering/Service Menu | Imported sources: 1.txt, 4.txt, To Add.txt. |
| `#78` | Testing mode (short form rarely used; mostly carrier-modified) | Diagnostics | Imported sources: 2.txt, 3.txt, 4.txt, To Add.txt. |
| `*#*#88#*#*` | Test Mode | Diagnostics | Imported sources: 1.txt, 4.txt, To Add.txt. |
| `*#135#` | Own Number Check Displays the device's own mobile number. | Info / Other | Imported sources: 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `#272*IMEI#` | DANGER: Reported CSC/sales code change associated with data wipe; syntax/template and behavior unverified. | **DANGEROUS / Reset** | Imported sources: 5.txt. |
| `#272IMEI#` | DANGER: Reported CSC/sales code change associated with data wipe; syntax/template and behavior unverified. | **DANGEROUS / Reset** | Imported sources: 2.txt, 3.txt, 4.txt, To Add.txt. |
| `*#0514#` | Sysdump (Alternate Access) Alternate method to access the System Dump menu (same as *#9900#) for system logs, trace files, and debugging tools. | Debugging | Imported sources: 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `*#0523#` | Display color calibration test | Diagnostics | Imported sources: 2.txt, 3.txt, 4.txt, To Add.txt. |
| `*#0588#` | Proximity Sensor Test A diagnostic test to check the functionality and calibration of the proximity sensor. | Diagnostics | Imported sources: 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `*#0589#` | Light Sensor Test Mode A diagnostic test for the Ambient Light Sensor for automatic brightness control. | Diagnostics | Imported sources: 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `*#0763#` | Sensorhub firmware service (rare) | Firmware/Info | Imported sources: 2.txt, 3.txt, 4.txt, To Add.txt. |
| `*#0782#` | RTC (Real-Time Clock) Test Used to test or check the status of the device's Real-Time Clock settings. | Configuration | Imported sources: 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `*#0808#*` | USB configuration menu; reported options include MTP, PTP, ADB, modem, RNDIS and mass storage, depending on firmware. Configuration changes possible. Alternate syntax as supplied; unverified. | Firmware/Info | Imported sources: 1.txt, 4.txt, To Add.txt. |
| `*#0827#` | Auto hardware test (select builds only) | Diagnostics | Imported sources: 2.txt, 3.txt, 4.txt, To Add.txt. |
| `##0842##*` | Test vibration & backlight | Diagnostics | Imported sources: 2.txt, 3.txt, 4.txt, To Add.txt. |
| `##0842#*` | Vibration & Backlight Test Initiates a manual test for the device's vibration motor and backlight functionality. | Diagnostics | Imported sources: 5.txt. |
| `#0842#` | Vibration & Backlight Test Initiates a manual test for the device's vibration motor and backlight functionality. | Diagnostics | Imported sources: 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `*#1106#` | Grip Sensor Test Used on devices with edge detection or grip sensors to test their functionality and feedback. | Diagnostics | Imported sources: 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `*#1111#` | FTA Hardware/Software Version Displays the FTA (Factory Test Application) Hardware and/or Software versions. | Firmware/Info | Imported sources: 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `##1575##` | Advanced GPS testing | Diagnostics | Imported sources: 2.txt, 3.txt, 4.txt, To Add.txt. |
| `*#2222#` | FTA Hardware/Software Version Displays the FTA (Factory Test Application) Hardware and/or Software versions. | Firmware/Info | Imported sources: 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `*#2263#` | RF Band Selection Accesses the Band Selection menu, allowing technicians to lock the device to specific cellular bands (2G/3G/4G/5G). | Configuration | Imported sources: 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `##2627##` | Cell Broadcast Test Mode (messaging signal test) | Diagnostics | Imported sources: 2.txt, 3.txt, 4.txt, To Add.txt. |
| `*#*#2627#*#*` | Cell Broadcast Test Mode | Diagnostics | Imported sources: 1.txt, 4.txt, To Add.txt. |
| `*#2929#` | Network Unlock Test Submenu Accesses a specific test submenu used by carriers/Samsung tools related to Network Unlock status and features. | Configuration | Imported sources: 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `*#3588#` | Engineering/QA menu on select firmware | Firmware/Info | Imported sources: 2.txt, 3.txt, 4.txt, To Add.txt. |
| `##4636##` | Android testing/phone information menu (Lenovo also listed); battery, usage statistics and network information reported. ADB enablement not established. | Diagnostics | Imported sources: 2.txt, 3.txt. |
| `*#7284#` | USB I2C Mode Control Accesses the menu to control the USB I2C Mode, which is crucial for internal modem diagnostics. | Diagnostics | Imported sources: 5.txt. |
| `##7594##` | Direct Power OFF configuration toggle | Configuration | Imported sources: 2.txt, 3.txt, 4.txt, To Add.txt. |
| `*#7594#` | Power Button Behavior Toggles the device setting to enable direct power off without the shutdown screen. | Configuration | Imported sources: 5.txt. |
| `*#7676#` | Sample Management SN | Info / Other | Imported sources: 1.txt, 4.txt, To Add.txt. |
| `##7780##*` | DANGER: Reported factory reset. Source claims a confirmation prompt; do not assume a prompt will appear. | **DANGEROUS / Reset** | Imported sources: 2.txt, 3.txt, 4.txt, To Add.txt. |
| `##7780#*` | DANGER: Reported factory reset. Source claims a confirmation prompt; do not assume a prompt will appear. | **DANGEROUS / Reset** | Imported sources: 5.txt. |
| `#7780#` | DANGER: Reported factory reset. Source claims a confirmation prompt; do not assume a prompt will appear. | **DANGEROUS / Reset** | Imported sources: 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `*#7785#` | DANGER: conflicting source descriptions: firmware update/reset sequence (wakeup/RTK timer) versus factory reset; may wipe data. Exact behavior unverified. | **DANGEROUS / Reset** | Imported sources: 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `##8255##` | GTalk Service Monitor | Info / Other | Imported sources: 2.txt, 3.txt, 4.txt, To Add.txt. |
| `##8255###` | GTalk Service Monitor Launches the Google Talk Service Monitor (often still works for general Google service diagnostics). | Diagnostics | Imported sources: 5.txt. |
| `*#8888#` | FTA Hardware Version Displays the FTA (Factory Test Application) Hardware Version. | Firmware/Info | Imported sources: 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `*#9999#` | Software Version Check An older or alternative code to display the primary Software Version. | Firmware/Info | Imported sources: 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `*#15987#` | Color LCD Test Used in some Samsung devices, often in conjunction with the color balance settings, for an internal LCD Color Calibration test. | Configuration | Imported sources: 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `*#32489#` | Ciphering Information | Info / Other | Imported sources: 2.txt, 3.txt, 4.txt, To Add.txt. |
| `*#35789#` | MCD Component Diagnostic Accesses the menu for MCD (Multi-Component Diagnostic) testing. | Diagnostics | Imported sources: 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `*#66336#` | CP Debug Level Accesses settings to view or adjust the CP (Core Processor) debug logging level. | Debugging | Imported sources: 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `*#77467#` | IMS Settings Viewer Displays the configuration settings for IMS (IP Multimedia Subsystem), used for VoLTE, VoWiFi, and RCS messaging. | Configuration | Imported sources: 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `*#77692#` | Proximity Test (Alternative) An alternative or supplementary test for the proximity sensor. | Diagnostics | Imported sources: 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `#77694#` | Analog-to-digital converter (ADC) configuration or diagnostic menu. | Debugging | Imported sources: 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `*#77694#*` | Analog-to-digital converter (ADC) configuration or diagnostic menu. Alternate syntax as supplied; unverified. | Debugging | Imported sources: 1.txt, 4.txt, To Add.txt. |
| `*#278886#` | Auto Answer settings | Configuration | Imported sources: 2.txt, 3.txt, 4.txt, To Add.txt. |
| `*#663366#` | Debug switch test | Debugging | Imported sources: 2.txt, 3.txt, 4.txt, To Add.txt. |
| `*#727728#` | Call Receive Mode Test A diagnostic tool for testing different modes of call reception. | Diagnostics | Imported sources: 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `*#872564#` | USB Logging Toggle Enables or disables USB logging (ADB debugging logs) for system diagnostics. | Debugging | Imported sources: 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `##1472365##` | GPS Test | Diagnostics | Imported sources: 2.txt, 3.txt, 4.txt, To Add.txt. |
| `*#2683662#` | Advanced engineering/service mode; network diagnostics. The shorter form is also described as Service Mode Command 1000. | Engineering/Service Menu | Imported sources: 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `*#4562580#` | OIS Auto Test Initiates an automatic test of the Optical Image Stabilization (OIS) system in the camera module. | Diagnostics | Imported sources: 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `*#6628378#` | OMC Feature Menu (CSC Config) Accesses the OMC (One UI Configuration) menu, which controls carrier-dependent features and regional settings (CSC). | Configuration | Imported sources: 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `#7412365` | Camera/internal module version check; GPS, light and audio modules are also mentioned. | Firmware/Info | Imported sources: 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `*#7412365#` | Camera/internal module version check; GPS, light and audio modules are also mentioned. | Firmware/Info | Imported sources: 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `*#7412365*` | Camera/internal module version check; GPS, light and audio modules are also mentioned. Alternate syntax as supplied; unverified. | Firmware/Info | Imported sources: 1.txt, 4.txt, To Add.txt. |
| `*#7412365*#` | Camera/internal module version check; GPS, light and audio modules are also mentioned. Alternate syntax as supplied; unverified. | Firmware/Info | Imported sources: 5.txt. |
| `*#7465625#` | Phone Lock Status Displays the device's network lock status (e.g., Network Lock, Subset Lock, SP Lock). | Configuration | Imported sources: 5.txt. |
| `#8827766#` | Galaxy Apps / Galaxy Store diagnostic or debug toggle ON. | Debugging | Imported sources: 2.txt, 3.txt, 4.txt, To Add.txt. |
| `*#88277*66#` | Galaxy Apps / Galaxy Store diagnostic or debug toggle ON. | Debugging | Imported sources: 1.txt, 4.txt, 5.txt, To Add.txt. |
| `*#8928378#` | Ranging Test Initiates a ranging test for certain network or sensor functionalities. | Diagnostics | Imported sources: 1.txt, 4.txt, 5.txt, To Add.txt. |
| `#12580369#` | Detailed hardware/software versions and RF calibration date. | Firmware/Info | Imported sources: 2.txt, 3.txt, 4.txt, To Add.txt. |
| `*#19242022#` | CDSP Restriction Check Checks the status or settings related to the Cellular Digital Signal Processor (CDSP) restriction. | Configuration | Imported sources: 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `*#22558463#` | Reset Total Call Time Resets the recorded total usage time for voice calls on the device. | Info / Other | Imported sources: 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `*#26833662#` | Advanced engineering/service mode; network diagnostics. The shorter form is also described as Service Mode Command 1000. | Engineering/Service Menu | Imported sources: 2.txt, 3.txt, 4.txt. |
| `2767*3855#` | DANGER: Reported immediate full factory reset without confirmation; firmware reinstallation claim unverified. | **DANGEROUS / Reset** | Imported sources: 5.txt. |
| `27673855#` | DANGER: Reported immediate full factory reset without confirmation; firmware reinstallation claim unverified. | **DANGEROUS / Reset** | Imported sources: 2.txt, 3.txt, 4.txt, To Add.txt. |
| `#88277633#` | Galaxy Apps / Galaxy Store diagnostic or debug toggle OFF. | Debugging | Imported sources: 2.txt, 3.txt, 4.txt, To Add.txt. |
| `*#88277*633#` | Galaxy Apps / Galaxy Store diagnostic or debug toggle OFF. | Debugging | Imported sources: 1.txt, 4.txt, 5.txt, To Add.txt. |
| `#0111*0000000#` | SIM Unlock (After Insert) Used in older or specific carrier models to initiate a manual SIM network unlock sequence after inserting a new SIM card. | Configuration | Imported sources: 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `*#3214789650#` | LBS Test Mode Accesses the LBS (Location-Based Service) Test Mode menu for GPS and location testing. | Diagnostics | Imported sources: 5.txt. |
| `7465625638*#` | Network Subset/Region Lock info | Configuration | Imported sources: 2.txt, 3.txt, 4.txt, To Add.txt. |
| `+30012012732+` | DRParser Mode Type this sequence into the Samsung Calculator app to launch the advanced internal debug and system manipulation menu. | Debugging | Imported sources: 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `#2732832553282#` | Data dump/upload/test menu | Debugging | Imported sources: 2.txt, 3.txt, 4.txt, To Add.txt. |
| `746562577*/27*/782*/228#` | Reported abbreviated SIM-lock syntax for SP, CP, subset and ACTIVA. Source notation is ambiguous/incomplete; preserved verbatim, not an executable recommendation. | Configuration | Imported sources: 2.txt, 3.txt, 4.txt, To Add.txt. |

***

## II. Manufacturer-Specific Engineering and Diagnostic Codes

### Google Pixel (Stock Android)

| Code | Function | Category | Notes |
| :--- | :--- | :--- | :--- |
| `*#*#7287#*#*` | **Pixel Diagnostics App** | Dedicated Diagnostics | Opens the built-in Pixel diagnostics application. |
| `*#*#2845#*#*` | **RIL (Radio Interface Layer) Test** | Network/Service Menu | Advanced testing for the communication stack. |
| `*#*#284#*#*` | **Save Snapshot Log** | Debugging | Forces the creation of a bug report (log file). |

### ASUS (Zenfone / ROG Phone)

| Code | Function | Category | Notes |
| :--- | :--- | :--- | :--- |
| `.12345+=` | **Open Engineering Mode** | Engineering/Service Menu | **Must be entered in the stock Calculator app.** |
| `*#*#7262626#*#*` | **Field Test Mode** | Network/Diagnostics | Shows network/cell tower data. |

### Xiaomi (MIUI / HyperOS)

| Code | Function | Category | Notes |
| :--- | :--- | :--- | :--- |
| `*#*#6484#*#*` | **Hardware Test Menu** (CIT Menu) | Hardware/System Diagnostics | The official Xiaomi quality control test suite. Imported description: Xiaomi: reported QC/CIT hardware test menu. ADB enablement not established. Imported sources: 1.txt, 4.txt, 5.txt, To Add.txt. |
| `*#*#6485#*#*` | Charging and Battery Info | Power/Diagnostics | Detailed battery health and charging parameters. |
| `*#*#86583#*#*` | **Enable VoLTE Carrier Check** | Network/Configuration | Forces the device to check for VoLTE support. |
| `##6484##` | Xiaomi: reported QC/CIT hardware test menu. ADB enablement not established. | Diagnostics | Imported sources: 2.txt, 3.txt. |

### OnePlus / Realme

| Code | Function | Category | Notes |
| :--- | :--- | :--- | :--- |
| `*#808#` | **Engineering Mode** (Hardware Diagnostics) | Engineering/Service Menu | Access to the main component testing suite. |
| `*#*#2947322243#*#*` | **Wipes Internal Memory** | **DANGEROUS / Reset** | **IMMEDIATELY** and fully wipes the device. Use with extreme caution. Existing report is unverified; do not assume a confirmation prompt will appear. |
| `##2346579##` | OnePlus: reported diagnostics/engineering menu. ADB enablement not established. | Engineering/Service Menu | Imported sources: 2.txt, 3.txt. |
| `*#*#2346579#*#*` | OnePlus: reported diagnostics/engineering menu. ADB enablement not established. | Engineering/Service Menu | Imported sources: 1.txt, 4.txt, 5.txt, To Add.txt. |

### LG

| Code | Function | Category | Notes |
| :--- | :--- | :--- | :--- |
| `3845#*\[Model No.]#` | **Secret Menu / Service Menu** | Service Menu |  |
| `*#*#372733#*#*` | Service Mode / FQC (Factory Quality Check) Menu | Service Menu |  |

### Huawei / Honor

| Code | Function | Category | Notes |
| :--- | :--- | :--- | :--- |
| `*#*#2846579#*#*` | **Project Menu / Engineering Mode** | Engineering/Service Menu | The main hidden configuration menu for Huawei/Honor. Imported description: Huawei: reported Project Menu / engineering menu. ADB enablement not established. Imported sources: 1.txt, 4.txt, 5.txt, To Add.txt. |
| `##2345##` | Honor: reported diagnostic menu. ADB enablement not established. | Diagnostics | Imported sources: 2.txt, 3.txt. |
| `*#*#2345#*#*` | Honor: reported diagnostic menu. ADB enablement not established. | Diagnostics | Imported sources: 1.txt, 4.txt, 5.txt, To Add.txt. |
| `##2846579##` | Huawei: reported Project Menu / engineering menu. ADB enablement not established. | Engineering/Service Menu | Imported sources: 2.txt, 3.txt. |

### Motorola

| Code | Function | Category | Notes |
| :--- | :--- | :--- | :--- |
| `*#*#2486#*#*` | Engineering Mode / Service Menu | Engineering | Imported description: Motorola: reported engineering mode. ADB enablement not established. Imported sources: 1.txt, 4.txt, 5.txt, To Add.txt. |
| `##3424#` | Diagnostic Mode | Diagnostics |  |
| `##2486##` | Motorola: reported engineering mode. ADB enablement not established. | Engineering/Service Menu | Imported sources: 2.txt, 3.txt. |

### TCL / Alcatel / BlackBerry (TCL-made Android Phones)

| Code | Function | Category | Notes |
| :--- | :--- | :--- | :--- |
| `*#2886#` | **Test Menu** (General hardware diagnostics) | Diagnostics | TCL/Alcatel common code. Imported description: ALCATEL: Reported engineering/diagnostic or ADB-related menu Imported sources: 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `*#*#2886#*#*` | Hardware Test Mode (BlackBerry Android) | Diagnostics |  |

### Sony

| Code | Function | Category | Notes |
| :--- | :--- | :--- | :--- |
| `*#*#737378423#*#*` | Service Menu (Specific Models) | Service | Imported description: Sony: reported service menu on older models. ADB enablement not established. Imported sources: 1.txt, 4.txt, 5.txt, To Add.txt. |
| `##737378423##` | Sony: reported service menu on older models. ADB enablement not established. | Engineering/Service Menu | Imported sources: 2.txt, 3.txt. |

### Vivo

| Code | Function | Category | Notes |
| :--- | :--- | :--- | :--- |
| `##225##` | Vivo: reported calendar/debug information menu. ADB enablement not established. | Debugging | Imported sources: 2.txt, 3.txt. |
| `*#*#225#*#*` | Vivo: reported calendar/debug information menu. ADB enablement not established. | Debugging | Imported sources: 1.txt, 4.txt, 5.txt, To Add.txt. |

### Infinix / Tecno

| Code | Function | Category | Notes |
| :--- | :--- | :--- | :--- |
| `##49##` | Infinix / Tecno: reported engineering or diagnostic menu; alternate code reported. ADB enablement not established. | Engineering/Service Menu | Imported sources: 2.txt, 3.txt. |
| `*#85#` | Infinix / Tecno: reported engineering or diagnostic menu; alternate code reported. ADB enablement not established. | Engineering/Service Menu | Imported sources: 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |

### Other Manufacturers (Misc.)

| Code | Function | Category | Notes |
| :--- | :--- | :--- | :--- |
| `*#899#` | Engineering Mode | Engineering | Manufacturer: **OPPO**. Imported description: OPPO: Reported engineering/diagnostic or ADB-related menu Imported sources: 1.txt, 2.txt, 3.txt, 4.txt, 5.txt, To Add.txt. |
| `*983*3641#` | Run Automatic Hardware Functional Test | Diagnostics | Manufacturer: **ZTE**. |
| `*#*#49#*#*` | Engineer Mode / Testing | Engineering | Manufacturer: **INFINIX/TECNO**. Imported description: Infinix / Tecno: reported engineering or diagnostic menu; alternate code reported. ADB enablement not established. Imported sources: 1.txt, 4.txt, 5.txt, To Add.txt. |

***

## III. Universal MMI Codes (Network & Call Management)

| Code | Function | Category | Notes |
| :--- | :--- | :--- | :--- |
| `*#21#` | Check Unconditional Call Forwarding Status | Network Settings; Call Management | Press Call as required. See where calls are diverted to immediately. Also listed in the original Samsung / General Android section(s). Imported description: Check unconditional call forwarding; press Call if required. Imported sources: 1.txt, 2.txt, 3.txt, 4.txt, To Add.txt. |
| `*#62#` | Check Call Forwarding When Unreachable Status | Call Management | See where calls go when the phone is off or out of range. Imported description: Check forwarding when unreachable; press Call if required. Imported sources: 1.txt, 2.txt, 3.txt, 4.txt, To Add.txt. |
| `*43#` | **Enable** Call Waiting | Call Management | Enables notification for an incoming second call. |
| `#43#` | **Disable** Call Waiting | Call Management | Disables the second incoming call notification. Imported description: Call waiting: sources list disable/check and also claim an enable function, but repeat the same check syntax for enable. Exact enable code not supplied; verify with carrier. Imported sources: 2.txt, 3.txt, 4.txt, To Add.txt. |
| `#31#` | Hide Caller ID (Temporary) | Call Management | Prevents your number from showing on the next outgoing call. Imported description: Caller ID presentation controls; hide/show mapping and temporary versus persistent effect are not established by the supplied files. Imported sources: 2.txt, 3.txt, 4.txt, To Add.txt. |
| `*31#` | Show Caller ID (Temporary) | Call Management | Ensures your number shows on the next outgoing call. Imported description: Caller ID presentation controls; hide/show mapping and temporary versus persistent effect are not established by the supplied files. Imported sources: 2.txt, 3.txt, 4.txt, To Add.txt. |
| `##004#` | Reported conditional call forwarding erasure/reset. | Call Management | Imported sources: 2.txt, 3.txt, 4.txt, To Add.txt. |
| `#004#` | Reported conditional call forwarding deactivation. | Call Management | Imported sources: 2.txt, 3.txt, 4.txt, To Add.txt. |
| `*#004#` | Reported conditional call forwarding status check. | Call Management | Imported sources: 2.txt, 3.txt, 4.txt, To Add.txt. |
| `*#43#` | Call waiting: sources list disable/check and also claim an enable function, but repeat the same check syntax for enable. Exact enable code not supplied; verify with carrier. | Call Management | Imported sources: 2.txt, 3.txt, 4.txt, To Add.txt. Original repository separately lists enable and disable entries; the uploaded sources repeat this syntax and are internally inconsistent. |
