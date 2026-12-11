
"""Tests for Magic Wand gesture recognition thresholds."""

import unittest


def recognize_gesture(gyro_x, gyro_z):
    """Recognize a gesture using the current Magic Wand thresholds."""
    if gyro_x is None or gyro_z is None:
        return None

    if abs(gyro_x) < 100 and abs(gyro_z) < 100:
        return None

    if gyro_x < -170:
        return "up"
    if gyro_x > 200:
        return "down"
    if gyro_z > 200:
        return "left"
    if gyro_z < -170:
        return "right"

    return None


class TestMagicWandGestures(unittest.TestCase):
    """Test the four directional gestures."""

    def test_up(self):
        self.assertEqual(recognize_gesture(-180, 0), "up")

    def test_down(self):
        self.assertEqual(recognize_gesture(210, 0), "down")

    def test_left(self):
        self.assertEqual(recognize_gesture(0, 210), "left")

    def test_right(self):
        self.assertEqual(recognize_gesture(0, -180), "right")

    def test_neutral_reading(self):
        self.assertIsNone(recognize_gesture(0, 0))

    def test_missing_sensor_reading(self):
        self.assertIsNone(recognize_gesture(None, 0))
        self.assertIsNone(recognize_gesture(0, None))

    def test_threshold_boundaries(self):
        self.assertIsNone(recognize_gesture(-170, 0))
        self.assertIsNone(recognize_gesture(200, 0))
        self.assertIsNone(recognize_gesture(0, 200))
        self.assertIsNone(recognize_gesture(0, -170))


if __name__ == "__main__":
    unittest.main()
