# Home Assistant Magic Wand 🪄

An open-source project exploring motion-controlled smart homes using a magic wand and Home Assistant.

The goal is to make controlling a smart home feel a little more magical, while keeping setup simple and allowing users to choose what each gesture does.

## Project Goals

- Recognize wand movements using motion sensors.
- Integrate with Home Assistant through a native custom integration.
- Allow users to select their own gyroscope sensor entities.
- Provide native gesture triggers for Home Assistant automations.
- Let users choose what each gesture does without hardcoding lights, switches, or other devices into the integration.
- Explore HACS support for easier installation.
- Keep processing local within Home Assistant wherever possible.

## Hardware

The current prototype uses:

- ESP32-WROOM-32 development board
- MPU6050 accelerometer and gyroscope
- Magic Wand prototype assembly
- Home Assistant running on a Raspberry Pi 5

The ESP32 supplies motion readings through sensor entities in Home Assistant. The Magic Wand integration uses the selected gyroscope sensors to recognize gestures and make them available to automations.

## Supported Gestures

The current prototype uses gyroscope X and Z readings to identify four directions.

| Gesture | Detection rule |
|---|---|
| Up | Gyro X below -170 |
| Down | Gyro X above 200 |
| Left | Gyro Z above 200 |
| Right | Gyro Z below -170 |

These thresholds are based on the current working prototype and may need adjustment for other hardware, sensor configurations, or wand movements.

The recognizer also uses a neutral-position check to rearm gesture detection between movements.

## Integration Design

The integration provides a configuration flow that allows users to select their own gyroscope X and Z sensor entities.

When a gesture is recognized, the integration emits a Home Assistant event named `magic_wand_gesture`, with a `gesture` value of `up`, `down`, `left`, or `right`.

The integration also provides a native **Gesture detected** automation trigger with a dropdown for selecting Up, Down, Left, or Right.

Users can decide what happens when a gesture is detected by creating their own Home Assistant automations. The integration does not require users to hardcode specific lights, switches, or other smart-home devices into its code.

For example, users could assign gestures to lighting, music playback, switches, or other Home Assistant actions.

## Development Status

**Working prototype — early development; not yet ready for general installation.**

The integration has been loaded and tested in a working Home Assistant environment with the physical ESP32 and MPU6050 prototype.

Current accomplishments include:

- Native Home Assistant custom integration and configuration flow.
- Selection of gyroscope sensor entities.
- Recognition of Up, Down, Left, and Right gestures.
- Native automation trigger with a gesture-selection dropdown.
- Successful end-to-end testing with a physical wand and Home Assistant automation.
- Automated validation workflows passing on the current development commit.

Further work is needed before recommending general installation.

### Planned Improvements

- Expand automated testing and edge-case coverage.
- Improve sensor validation, error handling, and setup guidance.
- Test configuration, reload, and removal behavior.
- Improve documentation and installation instructions.
- Evaluate HACS distribution.
- Improve gesture reliability across different hardware and movement styles.
- Design a compact wand enclosure and explore portable power options.

## Contributing

Suggestions, testing, documentation improvements, and ideas are welcome.

## License

This project is licensed under the MIT License.
