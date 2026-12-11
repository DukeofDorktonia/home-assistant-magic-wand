# Home Assistant Magic Wand 🪄

An open-source project exploring motion-controlled smart homes using a magic wand and Home Assistant.

The goal is to make controlling a smart home feel a little more magical, while keeping setup simple and allowing users to choose what each gesture does.

## Project Goals

- Recognize wand movements using motion sensors.
- Integrate with Home Assistant using a native custom integration.
- Allow users to select their own gyro sensor entities.
- Expose gestures so users can create their own automations.
- Avoid hardcoding lights, switches, or other devices into the integration.
- Explore HACS support for easier installation.
- Keep processing local within Home Assistant wherever possible.

## Hardware

The current prototype uses:

- ESP32-WROOM-32 development board
- MPU6050 accelerometer and gyroscope
- Bluetooth-enabled magic wand
- Home Assistant running on a Raspberry Pi 5

The ESP32 supplies motion readings. Home Assistant interprets the readings to recognize gestures.

## Supported Gestures

The current prototype uses gyro X and gyro Z readings to identify four directions.

| Gesture | Detection rule |
|---|---|
| Up | Gyro X below -170 |
| Down | Gyro X above 200 |
| Left | Gyro Z above 200 |
| Right | Gyro Z below -170 |

These thresholds are based on the current working prototype and may need adjustment for other hardware or wand configurations.

## Integration Design

The planned setup flow allows users to select their own gyro X and gyro Z sensor entities.

The integration is designed to emit a Home Assistant event named `magic_wand_gesture`, with a `gesture` value of `up`, `down`, `left`, or `right`.

Users will be able to decide what happens when a gesture is detected by creating their own Home Assistant automations.

For example, a user could assign one gesture to lighting, another to music, or another to a different smart-home action.

## Development Status

**Early development — not ready for general installation.**

The GitHub repository currently contains an initial integration structure and prototype gesture-recognition code. The code has not yet been validated through a complete Home Assistant installation and testing process.

Future work includes:

- Validate the integration manifest and configuration flow.
- Test gesture recognition and duplicate-trigger prevention.
- Improve sensor selection and error handling.
- Test setup and removal through Home Assistant.
- Add user-friendly gesture entities or event-based automation guidance.
- Prepare for HACS distribution.
- Improve wand detection and reliability.
- Design a compact wand enclosure.

## Contributing

Suggestions, testing, documentation improvements, and ideas are welcome.

## License

This project is licensed under the MIT License.
