# Scooter Dashboard Support

Use a Xiaomi or Ninebot dashboard with a VESC controller. The package connects the dashboard over UART and adds a live control panel, ride profiles, button gestures and diagnostics to VESC Tool.

**[Download 1.8-pre.7 · one VESC package](https://github.com/KnowledgeMonkey/Scooter_Dashboard_Support/releases/download/1.8-pre.7/Scooter-Dashboard-1.8-pre.7.vescpkg)** · [Release notes](https://github.com/KnowledgeMonkey/Scooter_Dashboard_Support/releases/tag/1.8-pre.7) · [Matching source](https://github.com/KnowledgeMonkey/Scooter_Dashboard_Support/tree/1.8-pre.7) · [Automated checks](https://github.com/KnowledgeMonkey/Scooter_Dashboard_Support/actions/runs/51090589347)

> [!IMPORTANT]
> This guide covers the experimental **1.8-pre.7** build. The default branch has different code. Use the linked package to get the features shown here. Version 1.7 has reported issues. Flash timing and SHU field mapping still need hardware testing. Investigate any intermittent braking before riding.

[Install](#installation) · [Upgrade](#upgrading) · [App UI](#app-ui) · [Dash](#original-g30-display) · [Music](#music) · [SHU](#shu-diagnostics) · [Troubleshooting](#troubleshooting)

<table>
<tr><td align="center"><b>Control</b><br><img src="screenshots/pre7/control.png" width="285" alt="Live speed, power and battery"></td><td align="center"><b>Gestures</b><br><img src="screenshots/pre7/gestures.png" width="285" alt="Headlight flash and motor switch"></td><td align="center"><b>Music</b><br><img src="screenshots/pre7/music.png" width="285" alt="Demo score and playback controls"></td></tr>
</table>

*The nine screenshots in this guide come from the packaged QML rendered in Qt with simulated controller data. Values illustrate the interface. They are not factory specifications or recommended motor settings.*

## Installation

The package targets **VESC firmware 7.00**. Supported dashboard families are Ninebot Max G30, Max G2 and Xiaomi M365, 1S, Essential and PRO 2. For G30D and G30LD select **G30**.

1. Secure the scooter with the driven wheel clear. Save the motor and app configuration in VESC Tool. Review the [controller settings and wiring diagrams](docs/hardware.md) before connecting the dashboard.
2. On the dashboard controller select **ADC** and **Current No Reverse Brake ADC2**. Check both lever mappings. For a second controller follow the CAN and **No App** settings in the hardware guide.
3. In **VESC Tool → VESC Packages → Load Custom**, select the downloaded `.vescpkg`. Install on each controller using CAN forwarding as needed.
4. Open **App UI → ⚙ → Setup**. Choose the dashboard model on the wired controller and **Slave** on the others. Choosing a model loads its defaults. Review both Software ADC switches and press **Save**.
5. Check the Lisp console for image-save errors before restarting. Verify neutral inputs, brake response, direction, mode limits and cruise cancellation on the stand.

## Upgrading

For a direct upgrade from **standalone G30-ID V2** or **1.8-pre.2 through pre.6** on the same controller, install over the existing package. Keep the current model and skip Reset. V2 keeps its original EEPROM locations. Mixed layouts, V1 and damaged storage remain unverified.

- **Before installation** use Setup → Export and keep a copy of the text. Record ID fields separately. The backup excludes the model and identity.
- **After restarting** verify ID, start speed, profiles and gestures. To restore a profile, use Import, review the fields and press Save. Reset returns the controller to Slave.

## App UI

Open the gear on the live dashboard. The back arrow returns to Control. Use **Save** for edited settings. Control buttons act immediately.

<table>
<tr><td align="center"><b>General</b><br><img src="screenshots/pre7/general.png" width="285" alt="Startup and lighting settings"></td><td align="center"><b>Modes</b><br><img src="screenshots/pre7/modes.png" width="285" alt="Eco, Drive and Sport profiles"></td><td align="center"><b>Setup</b><br><img src="screenshots/pre7/setup.png" width="285" alt="Dashboard model and input calibration"></td></tr>
<tr><td align="center"><b>el sus</b><br><img src="screenshots/pre7/advanced.png" width="285" alt="Sound and alarm preferences"></td><td align="center"><b>ID</b><br><img src="screenshots/pre7/id.png" width="285" alt="Empty serial and example versions"></td><td align="center"><b>Dash</b><br><img src="screenshots/pre7/dashboard.png" width="285" alt="G30 frame preview, startup beeps and cycling options"></td></tr>
</table>

| Where | What to check |
| --- | --- |
| **Control** | Speed, power, battery and trip data. Select Eco, Drive or Sport. Check lock and cruise status before touching the levers. |
| **General** | Startup mode, kick-start threshold, throttle ramp, lighting and button combinations. |
| **Modes** | Select which limits the package applies. Speed, current scaling, watts, field weakening and overmodulation have independent switches. |
| **Setup** | Dashboard model, throttle and brake inputs, calibration, temperature warnings, optional outputs and profile backups. |
| **el sus** | Enable individual sounds for power, lock, cruise, profile changes and alarms. |
| **ID** | Configure app replies for the serial and DRV, BLE, BMS and BMS2 versions. Empty serial uses the controller-derived ID. The installed firmware stays unchanged. |

[Full controls reference](docs/controls.md) · [Dashboard wiring](screenshots/wiring-dash.svg) · [Optional lighting and power circuits](docs/hardware.md#wiring)

### Gestures

**General → Gestures → Lichthupe** is off by default. Choose **Flashes** (1–5) and **Rate** (1, 2 or 3 Hz), then Save. A useful starting point is **3 flashes at 2 Hz**. Three quick brake taps trigger the entire sequence regardless of the count selected. Release after each tap, keep each press and gap under 450 ms and leave throttle and power button alone. A profile shortcut starting with two brake taps conflicts.

| Rate | Time with light reversed | Time between flashes at normal setting |
| --- | --- | --- |
| 1 Hz | 500 ms | 500 ms |
| 2 Hz | 250 ms | 250 ms |
| 3 Hz | about 167 ms | about 167 ms |

The lamp returns to its normal state after the last flash. An already lit headlight goes briefly dark. Avoid using this where continuous illumination is necessary. Timing depends on dashboard frame delivery. A direct upgrade from pre.5 preserves a single 250 ms pulse. Before downgrading, select one flash at 2 Hz and disable the switch, then Save. Older versions interpret any nonzero pattern as enabled.

### Original G30 display

Open **App UI → gear → Dash**, edit the settings and press **Save**. The preview uses example data. Turn the dashboard off and on while stationary to see the sequence. All custom views are optional. The normal speed readout is the default.

| Control | What the original display receives |
| --- | --- |
| Custom startup | Three numbers, half a second each, while stationary. Try `A0`, `C5`, `E9`. |
| Show battery % at startup | Battery percentage for the remainder of the first three seconds, including after an intro. |
| Startup beeps | Choose any of four half-second beats. Selecting a beat enables Power On Beep in el sus. Clear all beats for the standard behaviour. |
| Riding | Speed, blink speed, battery power, or speed alternating with power. Blink sends 0 for 250 ms each second. |
| Idle Display | Enable separately for Normal and Secret. Choose battery %, voltage, hottest VESC or motor in °C, range in km, current magnitude in A, or Cycle 4. |
| Cycle interval | 1–4 seconds per page. Cycle 4 rotates through battery %, voltage, VESC °C and motor °C. The riding cycle alternates speed and power. |

**Reading extended digits.** The left character represents tens and the right one is decimal. Type 00–99, A0–E9 or a number up to 149. For instance, A1 means 101 and C5 means 125. This is a display convention, not a hexadecimal byte. Actual glyphs, leading zeros and buzzer timing depend on the stock BLE firmware. The package does not draw graphics or change segment colours.

**Power** shows the magnitude of battery voltage × battery current, including regeneration, rounded to tens of watts. For example, 42 means 420 W, A0 means 1000 W and E9 is the ceiling at 1490 W. The fixed speed unit stays visible, so use standard Speed whenever an uninterrupted speed reading is needed. The firmware retains its separate fault field. Test on a stand first.

[Drive status and interrupted switch recovery](https://github.com/KnowledgeMonkey/Scooter_Dashboard_Support/blob/1.8-pre.7/DRIVE-DIAGNOSTICS.md)

## Music

Use **Music → Demo → Play** with one FOC controller, dashboard connected, unlocked, wheel stationary and both levers released. Playback energizes the motor. Keep the wheel clear and press Stop before touching it.

The player checks current, duty and RPM before starting. During playback it tolerates changes in those readings while still checking measured wheel speed, inputs and faults. The controller checks for missing playback frames after 300 ms.

| File | Conversion | Maximum |
| --- | --- | --- |
| MIDI | Highest active note, drums skipped, timing rounded to 40 ms | 60 s |
| MP3 / WAV | Mono, 2.4 kHz, signed 8-bit. Use USB and expect limited fidelity and possible gaps. | 15 s |

1. [Download music.py](https://github.com/KnowledgeMonkey/Scooter_Dashboard_Support/raw/refs/tags/1.8-pre.7/tools/music.py). Use Python with Tk. For MIDI run `py -m pip install mido`. For audio install FFmpeg on PATH.
2. Run `py music.py`, choose a file and leave the clipboard dialog open.
3. In **Music**, press **Paste**, then **Play**. The score is temporary and uses no EEPROM.

## SHU diagnostics

A G30 user confirmed that ScooterHacking Utility connects and shows the configured identity. The original dashboard handles BLE. The package does not rename its Bluetooth advertisement or change its security state.

The bridge previously returned the selected mode's limit for two different reads. In pre.5, Ninebot register `0x73` reports the profile's Sport setting and `0x74` reports Eco in tenths of km/h. The [ES protocol table](https://wiki.scooterhacking.org/lib/exe/fetch.php?media=ninebot_es_scooter_protocol_918.pdf#page=10) distinguishes normal and limited speed. The mapping to G30 Tools still needs confirmation. Separate Drive and motor-start readings and writes through SHU remain unverified. Use Modes and General for changes.

**To report an incorrect field**, park the scooter, enter `(setq app-trace t)` in the Lisp console, open Tools once and then enter `(setq app-trace nil)`. Repeat separately for a rename attempt. Include the SHU version and only the four-number rows showing destination, command, register and byte count. Leave out device identifiers, keys and full logs.

## Troubleshooting

| Symptom | First check |
| --- | --- |
| No drive after a switch | Release both levers and open **Check drive status**. Check kick-start speed and lock. Never clear a recovery marker or force output on. |
| Music ends early | Try Demo over USB. Check wheel movement, neutral readings, dashboard connection and controller faults. |
| App UI disappears or Bluetooth reads fail | These reports remain open. Check over USB and record the firmware version and Lisp errors before resetting anything. |
| Image save fails | Stop testing and inspect `:info` before restarting. This build is close to the project’s Lisp storage limit. |
| Unexpected dashboard fault number | Compare with the VESC fault list. The original dashboard may label the code differently. |

## ⚠️ Disclaimer

**Use at your own risk.** This is community software provided **as-is, without any warranty**
of any kind, express or implied. It controls a moving vehicle - a bug, misconfiguration, or
hardware fault could cause **loss of motor power, unintended acceleration or braking, or
failure of the lock, alarm, or cruise features**, potentially resulting in a crash, injury,
or damage.

By installing or using this package you accept **full responsibility** for it. The authors
and contributors accept **no liability** for any damage, injury, or loss arising from its use.

- **Test everything on a stand, wheels off the ground, before riding** - especially throttle,
  brake, mode limits, lock/unlock, and cruise control.
- **Cruise control is experimental** - verify the throttle/brake cancel works reliably before
  trusting it, and try it first at low speed on open ground.
- Set your motor current, battery, and temperature limits correctly in VESC Tool; this package
  does not protect your hardware from bad configuration.
- Riding a modified scooter may be illegal on public roads in your jurisdiction and may void
  warranties. Wear appropriate safety gear.

If you don't accept these terms, don't install it.

## 🙏 Thanks

- **Izuna, AKA13 and Netzpfuscher** - the original VESC dashboard scripts this package
  builds on
- **[Zodiak1993](https://github.com/Zodiak1993/vesc_m365_dash)** - rear/brake light wiring
  and the BMS, overmodulation and cruise-control ideas
- **[Benjamin Vedder](https://github.com/vedderb)** - VESC, VESC Tool, LispBM and the
  CAN code-server library
- **[Koxx3](https://github.com/Koxx3/SmartESC_STM32_v2)** - reference work for Xiaomi ESCs
- The **scooterhacking.org** community for guides and testing

## 🔗 See Also

https://github.com/Koxx3/SmartESC_STM32_v2 (VESC firmware for Xiaomi ESCs)
