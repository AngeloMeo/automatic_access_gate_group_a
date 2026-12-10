try:
    import RPi.GPIO as GPIO
except (ImportError, RuntimeError):
    from mock import GPIO
from automatic_access_gate_error import AutomaticAccessGateError

import math

class AutomaticAccessGate:

    PIR_PIN = 11
    SERVO_PIN = 12
    BUTTON_PIN = 16
    def __init__(self):
        GPIO.setmode(GPIO.BOARD)
        GPIO.setwarnings(False)
        GPIO.setup(self.PIR_PIN, GPIO.IN)

        GPIO.setup(self.SERVO_PIN, GPIO.OUT)
        self.servo_pwm = GPIO.PWM(self.SERVO_PIN, 50)
        self.servo_pwm.start(2.0)
        self.gate_angle = 0.0
        self.gate_open = False

        GPIO.setup(self.BUTTON_PIN, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)

    def is_person_detected(self) -> bool:
        sensor_value = GPIO.input(self.PIR_PIN)

        if sensor_value not in [GPIO.HIGH, GPIO.LOW]:
            raise AutomaticAccessGateError

        if sensor_value == GPIO.HIGH:
            return True
        elif sensor_value == GPIO.LOW:
            return False

    def set_gate_angle(self, angle: float) -> None:
        if (
                isinstance(angle, bool)
                or not isinstance(angle, (int, float))
                or not math.isfinite(angle)
                or angle < 0.0
                or angle > 180.0
        ):
            raise AutomaticAccessGateError

        angle = float(angle)
        duty_cycle = 2.0 + (angle / 18.0)

        self.servo_pwm.ChangeDutyCycle(duty_cycle)
        self.gate_angle = angle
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
        self.servo_pwm.stop()
        GPIO.cleanup()
