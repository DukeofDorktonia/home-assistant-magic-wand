

"""Tests for the Magic Wand's actual gesture recognizer."""

import importlib.util
import unittest
from pathlib import Path

# Load the recognizer directly so tests do not need Home Assistant installed.
GESTURE_PATH = (
    Path(__file__).parents[1]
    / "custom_components"
    / "magic_wand"
    / "gesture.py"
)

spec = importlib.util.spec_from_file_location(
    "magic_wand_gesture", GESTURE_PATH
)
if spec is None or spec.loader is None:
    raise ImportError("Could not load the Magic Wand gesture recognizer")

gesture_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gesture_module)
GestureRecognizer = gesture_module.GestureRecognizer


class TestMagicWandGestures(unittest.TestCase):
    """Test gesture recognition and re-arming."""

    def test_up(self):
        self.assertEqual(GestureRecognizer().recognize(-180, 0), "up")

    def test_down(self):
        self.assertEqual(GestureRecognizer().recognize(210, 0), "down")

    def test_left(self):
        self.assertEqual(GestureRecognizer().recognize(0, 210), "left")

    def test_right(self):
        self.assertEqual(GestureRecognizer().recognize(0, -180), "right")

    def test_neutral_reading(self):
        self.assertIsNone(GestureRecognizer().recognize(0, 0))

    def test_missing_sensor_readings(self):
        recognizer = GestureRecognizer()
        self.assertIsNone(recognizer.recognize(None, 0))
        self.assertIsNone(recognizer.recognize(0, None))

    def test_threshold_boundaries(self):
        recognizer = GestureRecognizer()
        self.assertIsNone(recognizer.recognize(-170, 0))
        self.assertIsNone(recognizer.recognize(200, 0))
        self.assertIsNone(recognizer.recognize(0, 200))
        self.assertIsNone(recognizer.recognize(0, -170))

    def test_repeated_gesture_requires_neutral(self):
        recognizer = GestureRecognizer()

        self.assertEqual(recognizer.recognize(-180, 0), "up")

        # Holding the same tilt must not trigger another gesture.
        self.assertIsNone(recognizer.recognize(-180, 0))

        # Returning both axes to neutral allows another gesture.
        self.assertIsNone(recognizer.recognize(0, 0))
        self.assertEqual(recognizer.recognize(210, 0), "down")

    def test_missing_readings_do_not_rearm(self):
        recognizer = GestureRecognizer()

        self.assertEqual(recognizer.recognize(-180, 0), "up")

        # Missing readings must not re-arm the recognizer.
        self.assertIsNone(recognizer.recognize(None, 0))
        self.assertIsNone(recognizer.recognize(0, None))

        # Another gesture must not trigger until genuine neutral readings.
        self.assertIsNone(recognizer.recognize(210, 0))

        # Genuine neutral readings re-arm the recognizer.
        self.assertIsNone(recognizer.recognize(0, 0))
        self.assertEqual(recognizer.recognize(210, 0), "down")


if __name__ == "__main__":
    unittest.main()
