# serial-pedal-keypress

## Connect a pedal to an RS-232 Dsub-9 serial port on a computer and simulate keypresses when the pedal is pressed.

- No microcontroller is needed
- Use 10 ohm resistor between GND and CTS
- Does not use RS232 protocol, completely dumb pedal
- Look for a pedal that is open circuit when not pressed.

The script is configured to use COM1 by default. When the pedal is pressed, it sends a shift keystroke. You will need to pip install pynput and pyserial. Wiring diagram is included.

```bash
python -m pip install pynput pyserial
```

[pynput docs - if you need to change what keypress is sent](https://pynput.readthedocs.io/en/latest/keyboard.html#controlling-the-keyboard)

## if you accidentally installed serial instead of pyserial:

- pip uninstall serial
- pip install --upgrade --force-reinstall pyserial
