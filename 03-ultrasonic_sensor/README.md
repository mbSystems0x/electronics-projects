# 03 - Ultrasonic Distance Sensor - Done

A basic distance measurement project using an ultrasonic distance sensor (HC-SR04) on an Arduino Uno R3. The sensor sends a short ultrasonic pulse, measures the echo return time, calculates the distance in centimeters, and prints the readings to the Serial Monitor every 100 ms.

![Photo 1](images/ultrasonic_senzor1.jpeg)
![Photo 2](images/ultrasonic_senzor2.jpeg)

## How it works

| State / Phase | Condition / Timing | Serial output | Notes |
|---|---|---|---|
| Trigger Pulse | `TRIG` held `LOW` for `2 us`, then `HIGH` for `10 us`, then `LOW` | None | Starts an 8-cycle 40 kHz ultrasonic burst |
| Echo & Calculation | Measures `HIGH` pulse duration on `ECHO` (`pulseIn`), `distance = (duration * 0.0343) / 2` | `Distance: <value>` (in cm) | Divides by 2 for round-trip travel at ~343 m/s (`0.0343 cm/us`) |
| Loop Delay | `100 ms` pause after printing | Repeats every ~100 ms | Continuous periodic distance polling |

## Parts

- Arduino Uno R3
- Breadboard and jumper wires
- 1 x HC-SR04 ultrasonic distance sensor

## Pin map

| Pin | Connected to |
|---|---|
| D9 | HC-SR04 `Trig` pin |
| D10 | HC-SR04 `Echo` pin |

The HC-SR04 ultrasonic sensor is powered from 5V and GND on the Arduino Uno R3. Serial Monitor baud rate is set to `9600`. Full schematic: [schematic/03-ultrasonic-sensor.pdf](schematic/03-ultrasonic-sensor.pdf)
![Schematic](schematic/03-ultrasonic-sensor.png)

## Build and upload

Requires VS Code with the PlatformIO extension.

pio run               # build
pio run -t upload     # upload to the board

