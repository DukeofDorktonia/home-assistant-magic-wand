# home-assistant-magic-wand
Home Assistant Magic Wand 🪄

An open-source project exploring how to control Home Assistant using a magic wand and motion gestures.

Project Goals

The goal is to make controlling a smart home feel a little more magical.

Control Home Assistant devices using wand gestures.

Use ESP32 hardware and motion sensors for gesture recognition.

Detect the wand over Bluetooth.

Create a simple, reliable Home Assistant integration.

Eventually make installation as easy as adding an integration through Settings → Devices & Services.

Hardware

Current prototype:

ESP32-WROOM-32 development board

MPU6050 accelerometer and gyroscope

Bluetooth-enabled magic wand

Home Assistant running on a Raspberry Pi 5

Working Gestures

The current prototype recognizes:

Wave up/down: turn a light on.

Wave left/right: turn a light off.

Development Roadmap

Document the working hardware and prototype.

Improve wand detection and gesture reliability.

Connect wand events to Home Assistant.

Develop a native Home Assistant integration.

Explore HACS support for easier installation.

Design a compact wand enclosure.

Status

Early development. The prototype demonstrates basic gesture-controlled lighting. Hardware, software, and installation methods may change as development progresses.

Contributing

Suggestions, testing, and ideas are welcome.

License

This project is licensed under the MIT License.
