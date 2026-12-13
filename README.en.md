# 🔐 Somfy Protexial / Protexiom / Protexial IO

[![GitHub Release][releases-shield]][releases]
[![License][license-shield]](LICENSE)

[![hacs_badge](https://img.shields.io/badge/HACS-Custom-41BDF5.svg?style=flat-square)](https://github.com/hacs/integration)
[![Maintainers](https://img.shields.io/badge/maintainers-@AuroreVgn%20|%20@the8tre-blue.svg?style=flat-square)](#)
[![Ko-fi](https://img.shields.io/badge/Ko--fi-Support-FF5E5B?style=flat-square&logo=ko-fi&logoColor=white)](https://ko-fi.com/aurorevgn)



![header](assets/header.png)

> [!NOTE]
> 📚 The detailed project documentation is available in the [Wiki](https://github.com/AuroreVgn/somfy-protexial/wiki), currently maintained in French.

## 🏠 My Home Assistant Projects

Discover all my Home Assistant integrations and projects on my dedicated page: [**🏠 Discover my Home Assistant Projects**](https://erra.me)

## ☕️ Support the project

If you find this integration useful and would like to support its development and maintenance:

<p>
  <a href="https://ko-fi.com/aurorevgn">
    <img src="https://storage.ko-fi.com/cdn/kofi4.png?v=3"
         alt="Support the project on Ko-fi"
         height="45">
  </a>
</p>

## 🌍 Other languages

[Français](README.md) | [English](README.en.md) | [Deutsch](README.de.md) | [Español](README.es.md) | [Italiano](README.it.md) | [Nederlands](README.nl.md) | [Português](README.pt.md)

## 📑 Table of contents

- [ℹ️ About](#toc-section-2)
- [📦 Installation](#toc-section-3)
- [⚙️ Configuration](#toc-section-4)
- [⚠️ Notes](#toc-section-5)
- [🤝 Contributions are welcome!](#toc-section-6)
- [🙏 Credits](#toc-section-7)

<a name="toc-section-1"></a>

<a name="toc-section-2"></a>

## ℹ️ About

🔀 This 2.2.x version is an **updated fork** of the original integration by [the8tre](https://github.com/the8tre).

The main objectives of this integration are to anticipate:

- the **shutdown of the 2G network** by providing a reliable alternative without having to replace the entire alarm system, allowing intrusion (or any other) alerts to be sent directly through Home Assistant and the smartphone application, including critical notifications (i.e. notifications that bypass silent mode).
- the [**shutdown of the Somfy Protexial/Protexiom servers**](https://forum.hacf.fr/t/integration-custom-centrale-somfy-protexial/23589/223) (although the impact is expected to be very limited).

This integration provides an interface with Somfy Protexial, Protexiom and Protexial IO alarm control panels.

Tested models:

| Model | Version | Status | Element pause |
| -------------- | --------------- | ------------------ | ------------------ |
| Protexial IO | `2013 (v10_13)` | :white_check_mark: | :white_check_mark: |
| Protexiom 5000 | `2013 (v10_3)` | :white_check_mark:  |
| Protexiom 600 | `2008` | ✅ | ✅ |
| Protexial | `2013 (v10_13)` | :white_check_mark:  |
| Protexial | `2013 (v10_14)` | :white_check_mark:  |
| Protexial | `2013 (v10_15)` | :white_check_mark: | :white_check_mark: |
| Protexial | `2010 (v7_9)` | :white_check_mark:  |
| Protexial | `2010 (v8_1)` | :white_check_mark:  |
| Protexial | `2008` | :white_check_mark:  |

⚠️ If your model is not listed here, it does **not** necessarily mean that it is unsupported. It may simply not have been tested yet or reported by users.

🔎 The integration provides real-time monitoring of the alarm system and its devices.

👉🏻 The integration allows you to control:

- 🚨 the alarm by zones (A, B, C)
- 🪟 roller shutters
- 💡 lights
- ⏸️ pause individual elements for maintenance (battery replacement)
- 🔄 dynamic configuration of the data refresh interval (see below)

🔃 The integration also supports resetting alarm, radio link and battery faults.

### 🌍 Panel interface languages

The integration automatically detects the language used by the alarm panel web interface.

The following Somfy interfaces are currently supported:

| Language | Prefix |
| --- | --- |
| 🇫🇷 French | `/fr/` |
| 🇩🇪 German | `/de/` |
| 🇬🇧 English | `/gb/` |
| 🇪🇸 Spanish | `/sp/` |
| 🇮🇹 Italian | `/it/` |
| 🇳🇱 Dutch | `/nl/` |

The alarm panel interface language is independent from the language used by Home Assistant.

#### The following entities are supported:

| Entity | Description | Version | Installer code required |
| ----------------------------------- | ----------------------------------------------------------- |-----------------------------------------------------------| :---: |
| `alarm_control_panel.alarme` | Supports `armed_away`, `armed_home`, `armed_night` modes | 1.2.4 | No |
| `cover.volets` | Open, close and stop. Position control is not supported | 1.2.4 | No |
| `light.lumieres` | On/Off (state maintained by the integration. It cannot detect whether the lights were switched using another method such as a remote control, wall switch or another integration.) | 1.2.4 | No |
| `binary_sensor.batterie` | Aggregated battery status | 1.2.4 | No |
| `binary_sensor.boitier` | Control panel status | 1.2.4 | No |
| `binary_sensor.communication_radio` | Radio communication status | 1.2.4 | No |
| `binary_sensor.communication_gsm` | GSM communication status | 1.2.4 | No |
| `binary_sensor.mouvement_detecte` | Motion detection status | 1.2.4 | No |
| `binary_sensor.porte_ou_fenetre` | Door or window status | 1.2.4 | No |
| `binary_sensor.camera` | Camera connection status | 1.2.4 | No |
| `sensor.signal_gsm_5` | GSM signal strength (/5) | 1.2.6 | No |
| `sensor.operateur_gsma` | GSM operator | 1.2.6 | No |
| `sensor.alarme_derniere_sync` | Last synchronization with the alarm (last value is restored after a restart) | 2.0.7 | No |
| `sensor.control_panel_date_and_time` | Last date and time read directly from the control panel (last value restored after a restart) | 2.1.x | Yes |
| `sensor.event_journal` | 10 most recent events from the control panel journal. The state is the latest event and the `events` attribute contains the detailed list | 2.2.0 | No |

#### The following binary sensors are created to represent every alarm device and expose their attributes:

| Entity | Description - Attributes | Version | Installer code required | PAUSE control (installer code) |
| ----------------------------------- | -------------------------------------------------------------------------------------------------------- | --------| :---: | :---: |
| `binary_sensor.do_ouvt_xxx` | Door contact - Attributes: battery, panel communication, fault, tamper, open/closed, paused | 2.0.0 | No | Yes, if supported |
| `binary_sensor.do_vitre_ouvt_xxx` | Window contact with glass-break detection - Attributes: battery, panel communication, fault, tamper, open/closed, paused | 2.0.0 | No | Yes, if supported |
| `binary_sensor.do_vitre_ouvt_xxx` | Acoustic glass-break detector - Attributes: battery, panel communication, fault, tamper, open/closed, paused | 2.0.0 | No | Yes, if supported |
| `binary_sensor.do_gar_xxx` | Garage door contact - Attributes: battery, panel communication, fault, tamper, open/closed, paused | 2.0.0 | No | Yes, if supported |
| `binary_sensor.dm_image_mvt_xxx` | Motion detector with image capture - Attributes: battery, panel communication, fault, tamper, paused | 2.0.0 | No | Yes, if supported |
| `binary_sensor.dm_mvt_xxx` | Motion detector - Attributes: battery, panel communication, fault, tamper, paused | 2.0.0 | No | Yes, if supported |
| `binary_sensor.tr_tel_xxx` | Alarm control panel - Attributes: battery, panel communication, fault, tamper | 2.0.0 | No | Not available |
| `binary_sensor.clavier_clv_xxx` | Keypad - Attributes: battery, panel communication, fault, tamper, paused | 2.0.0 | No | Yes, if supported |
| `binary_sensor.cl_lcd_clv_xxx` | LCD keypad - Attributes: battery, panel communication, fault, tamper, paused | 2.0.0 | No | Yes, if supported |
| `binary_sensor.sir_ext_xxx` | Outdoor siren - Attributes: battery, panel communication, fault, tamper, paused | 2.0.0 | No | Yes, if supported |
| `binary_sensor.sir_int_xxx` | Indoor siren - Attributes: battery, panel communication, fault, tamper, paused | 2.0.0 | No | Yes, if supported |
| `binary_sensor.d_fumee_fumee_xxx` | Smoke detector - Attributes: battery, panel communication, fault, paused | 2.0.0 | No | Yes, if supported |
| `binary_sensor.tc_multi_tlcmd_xxx` | Multi-channel remote control - Attributes: panel communication, paused | 2.0.0 | No | Yes, if supported |
| `binary_sensor.tc_4_tlcmd_xxx` | Multi-zone alarm remote control - Attributes: panel communication, paused | 2.0.0 | No | Yes, if supported |
| `binary_sensor.badge_bdg_axxx` | RFID badge - Attributes: panel communication, paused | 2.0.0 | No | Yes, if supported |

Attributes are available in the **Details** panel.

<img width="160" height="243" alt="image" src="https://github.com/user-attachments/assets/1fd0de09-5f3e-4dc0-b147-bb55593adf45" />

<img width="526" height="301" alt="image" src="https://github.com/user-attachments/assets/50ad793d-bddc-44b5-915a-b569b7cb5050" />

#### The following buttons are supported:

| Entity | Description | Version | Installer code required |
| ----------------------------------- | ----------------------------------------------------------- |-----------------------------------------------------------| :---: |
| `button.reinitialiser_defaut_alarme` | Reset alarm faults (motion, intrusion, tamper) | 2.0.7 | No |
| `button.reinitialiser_defaut_liaison_radio` | Reset radio communication faults between the control panel and sensors | 2.0.7 | No |
| `button.reinitialiser_defaut_piles` | Reset battery faults | 2.0.7 | No |
| `button.refresh` | Reset battery faults | 2.0.7 | No |
| `button.read_control_panel_date_and_time` | Reads the date and time currently stored in the control panel | 2.1.x | Yes |
| `button.synchronize_date_and_time` | Synchronizes the control panel date and time with Home Assistant local date and time | 2.1.x | Yes |
| `button.memory_open` * | **Open memory** — Puts the central unit into pause mode for up to 2 minutes for maintenance, including battery replacement; also allows device pairing. | 2.2.2 | Yes |
| `button.memory_close` * | **Close memory** — Ends the central unit's memory/pause mode. | 2.2.2 | Yes |



*The displayed entity IDs are examples; Home Assistant may generate localized IDs. These commands require installer credentials and a disarmed alarm. The central unit does not expose a PAUSE switch or a readable memory state.

#### ⏸️ Pausing / reactivating elements (version 2.1):

When **Installer** credentials are configured, the integration creates a `(PAUSE)` switch for each compatible element in the device **Diagnostic** category.

- **ON**: element active
- **OFF**: element paused
The command temporarily uses the **Installer** account, then automatically reconnects the **User** account.
The *Element list* page for the **Installer** user is detected with a fallback between `/fr/i_listelmt.htm` and `/i_listelmt.htm` to improve compatibility across control panel generations.

⚠️ If the URL is different on your control panel, please let me know so I can update the integration.

Icons match those used by the corresponding binary sensors.

> Somfy panels allow only one session at a time. The integration therefore handles the temporary session switch automatically when pausing or reactivating an element.

| Element PAUSE switch | Installer code required |
| --- | :---: |
| Compatible elements only | **Yes** |

#### 🔄 Dynamic refresh interval (version 2.1):
The integration's refresh intervals (armed and disarmed) are also available as `number` entities. Its value can be changed directly from the interface or by an automation to dynamically adapt how often the control panel is queried in order to [reduce its battery consumption](https://github.com/AuroreVgn/somfy-protexial/wiki/Optimisation-de-la-dur%C3%A9e-de-vie-des-piles-de-la-Centrale#avec-un-intervalle-de-rafraichissement-variable).

The selected values are preserved after reloading the integration or restarting Home Assistant.


#### ⚙️ Control panel general settings (version 2.1):

When **Installer** credentials are configured, the integration can also read and modify several general control panel settings from Home Assistant. Entities are created only when the corresponding setting is available on the control panel.

| Entité | Description | Paramètre Somfy | Installer code required |
| ------ | ----------- | --------------- | :---: |
| `number.entry_delay` | Entry delay, from 1 to 60 seconds | `tempoentree` | Yes |
| `switch.ding_dong_on_indoor_siren` | Enables or disables DING DONG on the indoor siren | `kiela` | Yes |
| `switch.transmitter_beep` | Enables or disables the transmitter beep | `bipontransmiter` | Yes |
| `select.siren_beep_level` | Siren beep level: Low, Medium or High | `biplevel` | Yes |
| `select.siren_ringing_level` | Siren ringing level: Low, Medium or High | `sirenlevel` | Yes |

Changes are made using the **Installer** account. Before each write, the integration reads the current control panel configuration form and changes only the requested setting in order to preserve all other settings.

The **Read control panel date and time** button reads the time actually stored in the control panel and updates the dedicated sensor. The **Synchronize date and time** button copies Home Assistant local date and time to the control panel. These functions also use the **Installer** account.

#### 📜 Event journal (version 2.2.0):

The integration exposes the control panel **event journal** through a dedicated sensor. The **10 most recent events** are available in the `events` attribute with date, time, event, related element and Somfy code. The sensor state is the latest event.

The journal is read with the **User** account, read-only, without using the Installer account. It is refreshed at most once every 5 minutes to limit requests to the control panel. If reading temporarily fails, the last known events are kept.

<a name="toc-section-3"></a>

## 📦 Installation

### Option A — Home Assistant Marketplace (HACS Default) — recommended

Somfy Protexial is now listed in the official HACS Default catalog. On Home Assistant versions that include the Marketplace:

1. Open **Settings → Marketplace**.
2. Search for **Somfy Protexial**.
3. Open its page and select **Install**.
4. Follow the instructions shown by Home Assistant.
5. Add the integration via **Settings → Devices & services → Add integration → Somfy Protexial**.

### Option B — Classic HACS

If you still use the classic HACS interface, install the integration using this button:

[![Open your Home Assistant instance and open a repository inside the Home Assistant Community Store.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?category=integration&repository=somfy-protexial&owner=AuroreVgn)

Or add it manually in HACS:

1. Open **HACS → Integrations → ⋮ → Custom repositories**.
2. Add `https://github.com/AuroreVgn/somfy-protexial`.
3. Select the **Integration** category.
4. Download **Somfy Protexial**.
5. Restart Home Assistant if needed, then add the integration via **Settings → Devices & services**.

### Option C — Manual installation

1. Download the [latest release archive](https://github.com/AuroreVgn/somfy-protexial/releases/latest).
2. In the directory containing `configuration.yaml`, create `custom_components` if needed.
3. Create `custom_components/somfy_protexial`.
4. Copy the contents of the `somfy_protexial` component into that directory.
5. Restart Home Assistant, then add the integration via **Settings → Devices & services**.


<a name="toc-section-4"></a>

## ⚙️ Configuration

- Add the integration using [![Open your Home Assistant instance and start setting up a new integration.](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=somfy_protexial) or manually.
- Settings → Devices & Services → + Add Integration → Somfy Protexial

### 1. Alarm control panel address

- Enter the URL of your alarm panel's local web interface:
  `http://192.168.1.234` or `http://192.168.1.234:9876`

</br>

<img src="assets/welcome.png" width="50%"><img src="assets/login_io.jpeg" width="50%">

### 2. User credentials

- Username: `"u"` (**keep the pre-filled value**)
- Password: Enter your usual password.
- Authentication code: Enter the code from your authentication card corresponding to the requested challenge.

<img src="assets/step2.png" width="50%">

### 3. Additional configuration

The available arming modes are based on the zones configured in your Somfy alarm control panel:

- **Away mode** (always configured): Zones A+B+C
- **Night mode** (optional): Any combination of A, B, C, A+B, B+C or A+C
- **Home mode** (optional): Any combination of A, B, C, A+B, B+C or A+C


**Arm/Disarm Code:** If you specify a code, it always remains required for disarming. The **Require code for arming** option lets you choose whether it must also be entered when arming.

**Refresh intervals:** two intervals, each from 0 second* to 24 hours (86,400 seconds):
- **armed** (at least one zone armed): default 60 seconds (using a shorter interval is not recommended, as the alarm web interface tends to become unstable);
- **disarmed**: default 86,400 seconds (24 h), to save the control panel batteries.

The integration switches automatically between them after each refresh.
*Setting `0` disables automatic refresh. The **Refresh data** button can then be used to force a manual synchronization at any time.
Both values can then be changed dynamically using `number` entities.

> [!NOTE]
> Arming/disarming from Home Assistant is picked up immediately. Arming from outside Home Assistant (keypad, remote, Somfy app) while disarmed is only detected at the next refresh (at most after the disarmed interval) or with the **Refresh data** button.

**Installer account (optional):** enter the Installer username (default: `i`) and password only if you want to use the `(PAUSE)` switches to pause or reactivate individual elements. Normal alarm control continues to use the **User** account. The Installer account is also required for date/time read and synchronization and for the general control panel settings described above.
<a name="toc-section-5"></a>

## ⚠️ Notes

### Home Assistant Lovelace Card (Status & Control)

A dedicated Lovelace [card](https://github.com/developpeurbox/somfy-protexial-card) has been developed specifically for this integration.

### Mushroom Template Card (Per-device details)

A Home Assistant template to display each alarm device and its attributes (battery, communication, etc.) is available [here](https://github.com/AuroreVgn/somfy-protexial/blob/main/assets/Template%20Home%20Assistant).

<img width="485" height="127" alt="image" src="https://github.com/user-attachments/assets/d4f385c0-0171-4968-b369-c4cb86d8409e" />

### Version compatibility

The compatibility list shown at the top of this page is **not exhaustive**. This integration may work with additional versions of Somfy alarm panels. Feel free to let me know if you've successfully tested another version!

The model year of your alarm web interface is displayed at the bottom of the pages:

<img src="assets/version.png" width="30%">

Some alarm panels also expose their firmware version through:

*http://192.168.1.234/cfg/vers*

or

*http://192.168.1.234:9876/cfg/vers*

### Using the original web interface

⚠️ **The alarm control panel only supports one active user session at a time. If you want to use the original web interface, you must temporarily disable this integration.**

### Using the original mobile application

⚠️ The official **Somfy Alarme** mobile application can still be used while this integration is active.

⚠️ The 'Somfy Alarme' application will no longer work once the [Somfy servers are shut down](https://github.com/AuroreVgn/somfy-protexial/wiki/Arr%C3%AAt-de-la-2G-et-des-serveurs-alarmsomfy.eu-%E2%80%90-%C3%A9tude-d'impact-et-solution#arr%C3%AAt-des-serveurs-somfyalarmeu).

### Reconfiguring the integration

The integration fully supports reconfiguration directly from the Home Assistant graphical interface.

<a name="toc-section-6"></a>

## 🤝 Contributions are welcome!

If you'd like to contribute, please read the [Contribution guidelines](CONTRIBUTING.md).

<a name="toc-section-7"></a>

## 🙏 Credits

This integration is largely based on the work of [@Ludeeus](https://github.com/ludeeus) and the [integration_blueprint][integration_blueprint].

---

[integration_blueprint]: https://github.com/custom-components/integration_blueprint
[hacs]: https://hacs.xyz
[hacsbadge]: https://img.shields.io/badge/HACS-Custom-orange.svg?style=flat-square
[license-shield]: https://img.shields.io/github/license/the8tre/somfy-protexial.svg?style=flat-square
[maintenance-shield]: https://img.shields.io/badge/maintainer-%40the8tre-blue.svg?style=flat-square
[releases-shield]: https://img.shields.io/github/v/release/AuroreVgn/somfy-protexial.svg?style=flat-square
[releases]: https://github.com/AuroreVgn/somfy-protexial/releases
[user_profile]: https://github.com/AuroreVgn
