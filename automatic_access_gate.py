try:
    import RPi.GPIO as GPIO
except (ImportError, RuntimeError):
    from mock import GPIO
from automatic_access_gate_error import AutomaticAccessGateError


class AutomaticAccessGate:

    PIR_PIN = 13

    def __init__(self):
        GPIO.setmode(GPIO.BOARD)
        GPIO.setwarnings(False)
        GPIO.setup(self.PIR_PIN, GPIO.IN)

    def is_person_detected(self) -> bool:
        sensor_value = GPIO.input(self.PIR_PIN)

        if sensor_value not in [GPIO.HIGH, GPIO.LOW]:
            raise AutomaticAccessGateError

        if sensor_value == GPIO.HIGH:
            return True
        elif sensor_value == GPIO.LOW:
            return False

    def set_gate_angle(self, angle: float) -> None:
        pass

    def update_gate(self) -> None:
        pass

    def close_gate_override(self) -> None:
        pass

    def cleanup(self) -> None:
        GPIO.cleanup()
