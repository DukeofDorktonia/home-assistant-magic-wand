"""Gesture recognition logic for the Home Assistant Magic Wand."""

NEUTRAL_LIMIT = 100


class GestureRecognizer:
    """Recognize directional gestures from gyroscope readings."""

    def __init__(self):
        """Initialize the recognizer."""
        self.armed = True

    def recognize(self, gyro_x, gyro_z):
        """Return a gesture name, or None when no gesture is detected."""
        if gyro_x is None or gyro_z is None:
            return None

        # Rearm only when both axes return to neutral.
        if abs(gyro_x) < NEUTRAL_LIMIT and abs(gyro_z) < NEUTRAL_LIMIT:
            self.armed = True
            return None

        if not self.armed:
            return None

        gesture = None

        if gyro_x < -170:
            gesture = "up"
        elif gyro_x > 200:
            gesture = "down"
        elif gyro_z > 200:
            gesture = "left"
        elif gyro_z < -170:
            gesture = "right"

        if gesture is not None:
            self.armed = False

        return gesture
