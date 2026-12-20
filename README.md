# Electronics Projects

My projects while learning electronics and microcontroller programming.
Each project lives in its own folder with code, schematic and a short README.

## Hardware and tools

- Arduino Uno R3 (Arduino Starter Kit)
- VS Code with PlatformIO
- KiCad for schematics
- UNI-T multimeter, breadboard, basic components

## Projects

| # | Project | Description | Status |
|---|---|---|---|
| 01 | [Traffic Lights](01-traffic-lights) | Car and pedestrian traffic light started by a button | Done |
|---|---|---|---|
| 02 | [Automated parking system](02-automated-parking-system) | Ramp that opens automaticaly | Done |
|---|---|---|---|
| 03 | [Ultrasonic Sensor](02-ultrasonic_sensor) | Basic principle on how ultrasonic sensor works | Done |
|---|---|---|---|
| 04 | [Joystick Module](04-joystick-module) | Basic principle on how joystick module works, with small pygame code to move ball around. | In Work |
More projects will be added here as I build them.

## Note on larger projects

Small projects live here, one folder per project. If a project grows
beyond a single folder (firmware, CAD, documentation, longer history),
it may be moved to its own repository. In that case, its folder here
is replaced by a short README with a link to the new location.

## Repository structure

Each project folder contains:

```
NN-project-name/
├── README.md        project description, parts, pin map
├── platformio.ini   board and build settings
├── src/main.cpp     source code
├── schematic/       KiCad project and exported PDF/PNG
└── images/          photos of the finished build and simulator pictures
```

## Build and upload

Open a project folder in VS Code with the PlatformIO extension, then:

```
pio run               # build
pio run -t upload     # upload to the board
```

## Credits

Some projects are based on or inspired by the Arduino Starter Kit book.
Projects with my own design are marked in their README.

## About

I am learning electronics hands-on, with the goal of building
more complex projects (robotics, sensors, wireless) over time.
