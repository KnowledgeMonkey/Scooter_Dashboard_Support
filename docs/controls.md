# Controls and settings reference

[Back to the installation guide](../README.md)

## 🛠️ Functions

One package for everything - the model is stored on the ESC and selected in the UI:

- **G30** - Ninebot G30 dashboard
- **M365/1S/PRO2** - Xiaomi M365, 1S, Essential and PRO 2 dashboards
- **G2** - Ninebot Max G2 dashboard. **Untested** - no G2 hardware has run it yet
- **Slave** - secondary ESC in a dual setup, only runs the CAN code server

### 🛞 Speed modes
- Three modes (Eco / Drive / Sport) plus three **secret** modes, each with its own speed,
  current, watts, field weakening and overmodulation
- **Current %** is a percentage of your Motor Current Max, capped at 100%; **Overmodulation**
  is floored at 1.0, so neither can overdrive the motor
- **Parameters** switches at the top of Modes decide which of the five the package writes
  at all. One switch covers normal and secret together, and anything switched off is left
  exactly as VESC has it - so you can keep your own field weakening setup
- Selectable startup mode, restored every time the dashboard is switched on
- The el sus tab has saved switches for profile changes, power on/off, lock/unlock, locked button presses, cruise start/stop/switching, the G2 horn, Find My Scooter and alarm beeps. Alarm Siren separately controls the motor tone. These switches cover sounds requested by this package; sounds produced independently by dashboard firmware are unchanged.

### 🎛️ Gestures
Lock, mode switching, headlight, secret mode and leaving secret mode are fully remappable:

- **Lever combination** - any mix of Brake / Throttle to hold, or none
- **Button presses** - 1-5, or **No** to fire from the levers alone after half a second
- **Locked** - restrict a gesture to the locked state only
- **Secret** turns the three secret modes on and off. While secret is on, the Modes gesture
  cycles the secret Eco / Drive / Sport set instead of the normal one
- **Secret OFF** is a second, separate gesture that can only ever *leave* secret mode - it
  does nothing when secret is already off, so it is a way out that cannot turn it on by
  mistake
- **Speed limit** - gestures stop working above **Disable Gestures above** in Setup. The
  default is 0.1 km/h, which means standstill only; raise it and you can change modes, the
  headlight or secret mode while riding. **Lock** and **power off** are the exceptions - they
  are never accepted with the wheel turning, whatever that is set to
- A gesture whose combination does not include a lever still needs that lever released to
  match, so let go of the throttle for those
- **FOC / BLDC** is a separate binding under Headlight. Choose the levers, lock state
  and number of power-button presses, or choose **Hold** for levers alone. At standstill,
  perform the gesture and release both levers within two seconds. The controller verifies
  the switch and waits at least one second before enabling drive. The G30 flashes red
  **81** for BLDC or **82** for FOC. AppUi shows red **DC** or **FC**. Alarms and controller
  faults take priority on the dash.
- This binding is off by default. An enabled four-tap shortcut carries over. Use it
  on a single controller with both motor modes configured. Each switch flips **Invert
  Motor Direction**. A power cycle reloads the saved motor settings. Existing bindings
  take priority if they share the gesture.
- Turning the scooter on always works, regardless of mapping

### 🔒 Lock & alarm
- Motor braked when pushed, alarm with beeping and optional siren on gyro or wheel movement
- The brake and the alarm share one speed threshold, so a wheel nudged by hand is ignored
  and anything faster is held
- Configurable thresholds and volume, and an optional "Disable Secret when Locked"

### 🚀 Cruise control
- Hold a steady speed with the throttle for the configured delay and the scooter keeps it
- **Cancels on any throttle or brake press** and your live lever takes over the same instant.
  It does not cancel on speed alone, so a bumpy road or traction control cannot drop it
- Arms only inside a configurable **min/max speed window** (default 5 - 100 km/h)
- The Setup switch is a **master switch**: with it off, cruise cannot be turned on from the
  Control tab, an app or a gesture

### 📱 Control tab
- Live speed dial with a power sub-dial that scales to the active mode's watt limit times
  the number of controllers on the bus, and a battery bar carrying charge in the middle
  with estimated range at whichever end is one solid colour
- **Four readouts** under the bar. Hold one to pick what it shows: voltage, battery or
  motor current, controller, motor or battery temperature, battery %, uptime or trip
  distance. Temperatures flash red above their warning thresholds
- **Uptime, trip distance and consumption count the ride, not the controller.** Switching
  the dashboard off and on again starts them over, as a VESC reboot would. The VESC's own
  totals and the odometer are left alone
- A disabled function reads as off: with cruise or secret switched off in Setup, its button
  greys out and stops responding rather than sitting there coloured
- Buttons for power, lock/unlock, headlight, secret, cruise and mode selection

### 🔗 Third-party app support
**NineDash**, **m365 Tools** and the **official Segway Ninebot app** connect over the
dashboard's own BLE module, so no extra hardware or wiring is needed. Tested on a G30,
including pairing.

- **Live data** - speed, battery %, voltage, current, power, temperature, odometer, trip
  distance and time, average speed, range, error and alarm codes
- **Controls** - lock/unlock, headlight, rear light, cruise, speed mode, secret, buzzer and
  "find my scooter". Apps have no headlight, secret or speed-mode control of their own, so
  three of theirs are borrowed: **KERS** selects the speed mode, **Walk mode** toggles
  secret, **Direct power control** toggles the headlight
- **Battery screen** is populated on Xiaomi - the BMS is emulated
- **Shutdown from the app** switches the dashboard off, refused above walking pace
- Can be turned off in **ID**

### 💡 Lights
- **Auto headlight** at power on
- **Rear / brake light** on the servo pin: dim tail light following the headlight (or always
  on), full or blinking brake light while braking. **Tail Light Brightness** sets how dim,
  in ten steps from 10 to 100%
- **Headlight and tail light off when locked**, each on its own switch, restored on unlock

### 🖥️ Dashboard
- **Idle display** - while standing still the dash speed readout shows battery %, pack
  voltage, controller or motor temperature instead. Set separately for normal and secret modes
- **BMS battery %** - a reporting VESC BMS supplies the percentage, and its pack
  temperature raises the dash warning outside a hot and a cold limit you set
- **Use Imperial Units** - dash speed, every speed setting and every temperature switch
  between km/h with °C and mph with °F
- **Temperature warning icon** with configurable thresholds
- **Faults reach the dashboard** - the controller's own fault code goes into the dash's
  error field, so the display flashes it. The number is a **VESC** fault code shown by a
  dashboard that reads it against the scooter's own table, so read it as a VESC one
- **Ninebot Max G2** - the handlebar **horn** sounds the dash buzzer, and **holding the turn
  signal button** for three seconds toggles cruise control
- A long button press turns the dashboard off

### 💾 Backup
- **Export** in Setup puts the profile settings (excluding identity and model) on the clipboard as a short block of
  text - paste it into a note, a file or a message to keep it
- **Import** takes that text back, fills in every field, and waits for you to press
  Save. The model is not part of a backup, since it belongs to the unit
- VESC Tool gives a package no way to write a file on the phone or the desktop, so a
  backup travels as text rather than as a download
- ⚠️ **Installing a new version returns every setting to its default**, so export
  before you update and import afterwards. The model is kept, and the light
  compensation calibration has to be run again

### 🎚️ Throttle & brake
- **Legal Throttle Ramp (s)** beside Start Speed sets the time from idle to full dashboard
  throttle in normal Eco, Drive and Sport. Default 1 second; 0 disables it (maximum 10).
  It arms on a released lever with the recommended ADC2 brake setup and increasing throttle
  voltage. Lowering the throttle is immediate. Secret profiles and pin throttle bypass it.
- **Software ADC** per channel - take throttle from the dashboard and leave brake on a lever
  wired to the ADC pin, or the other way round
- **Light compensation** - the headlight sags throttle/brake voltage non-linearly, so this
  applies an affine correction (offset + gain) rather than a flat offset. A guided wizard in
  Setup measures it. The motor stays disengaged throughout, so **no stand is needed**
- **Legal Start Speed** and **Secret Start Speed** in General set the kick-start threshold for each profile. Both inherit the previous shared value on upgrade.

### 🔌 Dashboard power control
- **ADC1** or **ADC2** switches the dashboard's supply through a MOSFET: **3.3 V on the
  chosen pin while the scooter is on, 0 V when it is off**
- Because the pin stays low until the script runs, the dashboard no longer shows error 10
  while the VESC boots
- Off by default. The chosen pin is detached from the ADC app, so it stops working as a lever
  input - on ADC2 that costs the brake, on ADC1 the throttle, unless that lever comes from
  the dashboard. The UI warns in red when it does

### 🛡️ Robustness
- **Dash link watchdog** - if the dashboard goes quiet mid-ride the package stops driving the
  ADC override and drops cruise, so the controller's own command timeout releases throttle
  and brake. The window follows the measured frame rate, so connecting an app cannot trip it
- **CAN slaves are told to stop** with the master, rather than holding their last command
  until it times out
- **App replies share the dashboard transmission** - replies are composed in advance and carried
  inside the dash reply the controller was going to send anyway
- Hardened UART frame parsing and supervised reader threads
- Runs from flash; settings stored on the ESC with versioned automatic migrations
