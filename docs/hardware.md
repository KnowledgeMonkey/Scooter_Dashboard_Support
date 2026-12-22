# Controller configuration and wiring

[Back to the installation guide](../README.md)

## Required VESC configuration

The package feeds the throttle and brake from the dashboard into the VESC's ADC app, so a
few controller settings must be set (in VESC Tool, not the package UI):

**On the dashboard unit (master):**

- **App Settings -> General -> App to Use = `ADC`**
- **App Settings -> ADC -> General -> Control Type = `Current No Reverse Brake ADC2`**
- **App Settings -> ADC -> General -> Multiple VESCs Over CAN = `True`** (dual-motor setups)
- **App Settings -> ADC -> General -> Negative Ramping Time = `0.00 s`** - the dashboard
  already sends the lever position ten to forty times a second, so a second ramp on top of
  it only delays what the rider asked for
- **App Settings -> ADC -> General -> Update Rate = `1000 Hz`** - the package overrides the
  ADC input as each dash frame arrives, and a slow update rate makes the app read a stale
  override between frames
- Keep **Software ADC** enabled in the package **Setup** tab (default) - the dashboard
  supplies throttle/brake over UART; the package overrides the ADC app inputs. Throttle
  and brake are switchable separately, so you can take one from the dashboard and leave
  the other on a lever wired to the ADC pin.
- For accurate battery % and range, set your pack under
  **Motor Settings -> Additional Info -> Battery**: type, cell count and Ah.

**On every other unit (slave):**

- **App Settings -> General -> App to Use = `No App`** - a running ADC app on the slave
  fights the master's commands and causes stuttering.

**Lever detection (throttle/brake "pressed"):**

- **App Settings -> ADC -> Mapping -> `ADC1 Start voltage` / `ADC2 Start voltage`** define
  where the levers start responding. The package reuses exactly these values to decide when
  a lever counts as pressed - for gestures, the brake light and cruise cancel - so there is
  no separate deadband to configure. Map your levers properly in VESC Tool and everything
  else follows.

**For cruise control (optional):**

- **App Settings -> ADC -> Buttons -> enable `Cruise Control`** (leave it *not* inverted).
  The package uses the VESC's built-in cruise button, so this must be on.

**For the rear / brake light (optional):**

- **App Settings -> General -> enable `Servo Output`**. The light is driven as PWM on the
  SERVO/PPM pin, and that pin stays dead until this is enabled - the package can look
  correctly configured and still produce no light without it.
- Make sure **App to Use** is not `PPM` (or `PPM and UART`), which would claim the same pin
  as an input. With `ADC` (as above) the pin is free to drive the light.

After changing controller settings, write the configuration to each unit and power-cycle.

## Wiring

![Dashboard connection](../screenshots/wiring-dash.svg)

| Qty | Part |
|---|---|
| 1 | Capacitor 220 µF, 25 V, low ESR, 105 °C, electrolytic, THT, ±20% |
| 1 | Capacitor 1 µF, 50 V, X7R, ceramic, THT, ±10% |
| 1 | Resistor 1 kΩ, 0.25 W, THT |
| 1 | Clip-on ferrite, 5 mm inner diameter - *optional* |

ℹ️ **Both capacitors are optional** - the connection works without them. They are
there to stop **phantom button presses**, where the scooter reacts to presses
nobody made. The **220 µF** across **5V and GND** is a reservoir for current
spikes, and the **1 µF** across the **green button line and GND** keeps noise off
it. If you get phantom presses, fit them; if you never do, you can leave them out.

Nothing goes on the yellow UART line. Fit the capacitors as close to the dashboard
as the wiring allows. The electrolytic is polarised: its **marked leg is the minus
and goes to GND**, getting that backwards will destroy it. The ferrite clips over
the whole bundle anywhere along its length.

### Rear / brake light (optional)

Driven from the **servo/PPM pin** through an N-channel MOSFET (PWM at 200 Hz - dim tail
light, full brightness brake light).
Wiring by [Zodiak1993](https://github.com/Zodiak1993/vesc_m365_dash).

Two things must both be set or the light stays dark:

1. **VESC Tool -> App Settings -> General -> `Servo Output` = enabled**
2. **Setup tab -> `Tail Light Output (Servo/PPM)`** - the master switch. With it off the servo/PPM
   pin is never touched, so it stays free for something else

> ⚠️ **Check what your VESC's 5V output can supply before wiring it this way.**
> The dashboard runs from that rail, and a rear/brake light or headlight draws
> from the same one. On some VESCs it is not enough for all of it. If yours is
> marginal, power the lights (and/or the dashboard) from a separate step-down
> converter off the main battery instead, sharing a common ground with the VESC.

![Rear / brake light](../screenshots/wiring-taillight.svg)

**Which leg is which.** Hold the MOSFET with the printed face towards you and the
legs pointing down:

| Leg | | Connects to |
|---|---|---|
| 1 - left | Gate | servo output, plus the 10 kΩ down to GND |
| 2 - middle | Drain | the tail light's negative wire |
| 3 - right | Source | GND |

The metal tab is internally connected to leg 2 (Drain), so treat it as live and
don't let it touch anything.

### Dashboard power control (optional)

Switches the step-down converter that feeds the dashboard, with a P-channel MOSFET
on the battery side driven from ADC1 or ADC2 - 3.3 V on that pin while the scooter
is on, 0 V when it is off. The optocoupler keeps the pack away from the VESC's
3.3 V pin, and the two sides share nothing at all - the step-down's ground goes
straight to the battery, both optocoupler pins sit on VESC GND.

Set **Setup tab -> `Dashboard Power Pin`** to whichever pin you wired, and leave
that channel's software ADC off.

![Dashboard power control](../screenshots/wiring-dash-power.svg)

| Part | | |
|---|---|---|
| Q1 | IRF9540N | P-channel, source to the battery, drain to the step-down |
| U1 | PC357 | optocoupler, isolates the 3.3 V pin from the pack |
| D2 | BZX79-C10 | clamps the gate to 10 V below the source |
| R1 | 10 kΩ | holds the gate at the source, so the default is off |
| R2 | 27 kΩ | gate pull-down through the optocoupler |
| R3 | 220 Ω | LED current from the 3.3 V pin |

> ⚠️ **These values are for a 15S pack.** R1 and R2 divide the pack voltage to set
> how hard the MOSFET is driven, so a different cell count needs different
> resistors - too low and the MOSFET only partly turns on and overheats.
>
> **Ceiling is 80 V, and the optocoupler sets it.** While the MOSFET is off its
> collector sits at the full pack voltage, which is the PC357's limit - so **above
> 18S the optocoupler has to change too**, not just the resistors. The IRF9540N
> itself is good to 100 V.

The MOSFET's tab is the Drain and sits at battery voltage - treat it as live.
