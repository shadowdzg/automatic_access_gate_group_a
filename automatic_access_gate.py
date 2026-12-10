try:
    import RPi.GPIO as GPIO
except (ImportError, RuntimeError):
    from mock import GPIO

from automatic_access_gate_error import AutomaticAccessGateError


class AutomaticAccessGate:

    PIR_PIN = 11

    def __init__(self):
        GPIO.setmode(GPIO.BOARD)
        GPIO.setup(self.PIR_PIN, GPIO.IN)

    def is_person_detected(self) -> bool:
        motion = GPIO.input(self.PIR_PIN)

        if motion == GPIO.HIGH:
            return True

        elif motion == GPIO.LOW:
            return False

        else:
            raise AutomaticAccessGateError(
                "Invalid PIR sensor reading"
            )

    def set_gate_angle(self, angle: float) -> None:
        pass

    def update_gate(self) -> None:
        pass

    def close_gate_override(self) -> None:
        pass

    def cleanup(self) -> None:
        GPIO.cleanup()