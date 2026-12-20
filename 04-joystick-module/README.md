# 04 - Joystick Circle Control - In Work

An analog joystick controller project using an Arduino Uno R4 that reads X/Y axes and button state, sends comma-separated values over Serial, and moves a circle in a `1000x1000` Pygame window. X and Y coordinates map to the circle position, while `button_state` switches the circle color between green (default / released) and blue (pressed).

![Photo 1](images/joystick1.jpeg)
![Photo 2](images/joystick2.jpeg)

## How it works

| State / Phase | Condition / Timing | Serial output (`9600` baud) | Pygame behavior |
|---|---|---|---|
| Sampling & Debounce | Every `50 ms` loop cycle (`ezButton` debounce set to `50 ms`) | Reads `A1` (`VRX`), `A0` (`VRY`), and `D2` (`SW`) | Polls serial buffer when `ser.in_waiting > 0` |
| Serial Transmission | Formatted as `xValue,yValue,bValue` with newline | `<x>,<y>,<b>` (`0–1023` for axes, button state on `D2`) | Splits by `,` and parses three integers (`try/except ValueError`) |
| Circle Rendering | Continuous frame loop on `1000x1000` black window | Same stream | Maps `0–1023` to `0–1000` for `(x, y)` (`radius = 25`); draws blue when button is pushed (`button_state == 0`), otherwise green |

## Parts

- Arduino Uno R4
- Breadboard and jumper wires
- 1 x Analog joystick module (`VRX`, `VRY`, `SW`)

## Pin map

| Pin | Connected to |
|---|---|
| A0 | Joystick `VRY` (Y-axis analog output) |
| A1 | Joystick `VRX` (X-axis analog output) |
| D2 | Joystick `SW` (pushbutton switch with `50 ms` debounce via `ezButton`) |

The joystick module is powered from the Arduino Uno R4 5V and GND pins. Full schematic: [schematic/04-joystick.pdf](schematic/04-joystick.pdf)
![Schematic](schematic/04-joystick.png)

## Build and upload

Requires VS Code with the PlatformIO extension. Include `arduino-libraries/ezButton` (or the `ezButton` library name matching your PlatformIO registry) in `platformio.ini` under `lib_deps`.
pio run               # build
pio run -t upload     # upload to the board


## Pygame setup and run

Requires Python with `pygame` and `pyserial` installed:
pip install pygame pyserial
python <script_name>.py

On startup, the script auto-selects the serial port if only one is available or lets you pick from detected ports, then opens a `1000x1000` window controlled by the joystick.