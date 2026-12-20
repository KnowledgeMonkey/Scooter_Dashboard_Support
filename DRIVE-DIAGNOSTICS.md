# Drive diagnostics, experimental
Based on release-1.1-legal-ramp at b3702ea. Single controller, both modes configured. The combined build includes ID settings in separate slots. Do not mix with the old standalone G30-ID builds. Slot 119 is the interrupted-switch marker and slot 118 is the shortcut flag. Both are serial words in the old standalone G30-ID builds. The shared version 420 does not prove that the layout matches. The guard checks for some incompatible values, not every possible combination. Never clear a marker or enable output manually to resolve a fault.

81/DC and 82/FC report a verified motor configuration, not permission to move. The existing switch also changes direction inversion. Do not ride with intermittent output or communications. On a secured bench with the drive wheel clear and stationary, release both levers. A full second of valid neutral input is required. A failed idle check restarts that interval. Lock and kick-start still apply afterwards.

Use Check drive status under FOC / BLDC. The snapshot is read-only. Hold release waits for levers, neutral waits for stable idle, blocked requires checking the motor configuration and storage, nil means no switching hold. An enabled output flag alone does not establish that the motor is safe. For an installed unmodified shortcut build the same fields can be read from the Lisp console with

    (list drive-hold off lock (start-speed-reached cur-speed-kmh) (app-is-output-disabled) (get-fault) (app-adc-range-ok) (gesture-levers true) img-ok)

Fields are hold, off, locked, start threshold reached, output disabled, fault, ADC valid, lever mask (-1 stale, 0 released, 1 brake, 2 throttle, 3 both), image saved. If neutral persists, record the following without changing the controls.

    (list (get-rpm) (get-current) (get-duty) thr-corr-v (conf-get 'adc-v1-start) (get-adc-decoded 0) (get-adc-decoded 1))

Check :info and img-ok on the actual controller. A missing UI and a failed firmware read have not been attributed to a specific cause. Record whether the VESC firmware is readable over USB while Bluetooth fails, before any reset. Distinguish the VESC radio from dashboard BLE. Do not disconnect live battery wiring to diagnose a software issue.

Firmware reference for 7.00
https://github.com/vedderb/bldc/blob/release_7_00/applications/app_adc.c#L334-L342
https://github.com/vedderb/bldc/blob/release_7_00/motor/mc_interface.c#L366-L399
https://github.com/vedderb/bldc/blob/release_7_00/conf_general.c#L290-L326

When hold is neutral the new UI requests a second, read-only sample. This is a separate instant. BLDC tracks back-EMF while off, so duty is worth checking before assuming the lock or the key sequence caused the delay. The existing absolute duty limit remains 0.01. A good snapshot does not prove that the entire preceding second passed.
https://github.com/vedderb/bldc/blob/release_7_00/motor/mcpwm.c#L1362-L1433
