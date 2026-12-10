import math

try:
    import RPi.GPIO as GPIO
except (ImportError, RuntimeError):
    from mock import GPIO

from automatic_access_gate_error import AutomaticAccessGateError


class AutomaticAccessGate:

    PIR_PIN = 11
    SERVO_PIN = 12
    BUTTON_PIN = 16

    def __init__(self):
        GPIO.setmode(GPIO.BOARD)

        # Block 1: PIR sensor
        GPIO.setup(self.PIR_PIN, GPIO.IN)

        # Block 2: Servo motor
        GPIO.setup(self.SERVO_PIN, GPIO.OUT)

        self.servo = GPIO.PWM(self.SERVO_PIN, 50)
        self.servo.start(2.5)

        self.gate_angle = 0.0
        self.gate_open = False

        # BLOCK 4: Manual override button

        GPIO.setup(
            self.BUTTON_PIN,
            GPIO.IN,
            pull_up_down=GPIO.PUD_DOWN
        )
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

        if (
            isinstance(angle, bool)
            or not isinstance(angle, (int, float))
            or not math.isfinite(angle)
            or not 0.0 <= angle <= 180.0
        ):
            raise AutomaticAccessGateError(
                "Invalid gate angle"
            )

        duty_cycle = 2.5 + (float(angle) / 18.0)

        self.servo.ChangeDutyCycle(duty_cycle)

        self.gate_angle = float(angle)
        self.gate_open = angle > 0.0

    def update_gate(self) -> None:
        if self.is_person_detected():
            self.set_gate_angle(90.0)
        else:
            self.set_gate_angle(0.0)

    def close_gate_override(self) -> None:

        button_state = GPIO.input(self.BUTTON_PIN)

        if button_state == GPIO.HIGH:
            self.set_gate_angle(0.0)

    def cleanup(self) -> None:
        self.servo.stop()
        GPIO.cleanup()