import unittest


class MyTestCase(unittest.TestCase):
    def block1(self):
        from automatic_access_gate import AutomaticAccessGate
        from mock import GPIO

        gate = AutomaticAccessGate()

        # Test 1: Motion detected
        GPIO._pin_states[11] = GPIO.HIGH
        print(gate.is_person_detected())  # True

        # Test 2: No motion
        GPIO._pin_states[11] = GPIO.LOW
        print(gate.is_person_detected())  # False

        # Test 3: Invalid reading
        GPIO._pin_states[11] = 5

        try:
            gate.is_person_detected()
        except Exception as e:
            print(type(e).__name__, e)

        gate.cleanup()


if __name__ == '__main__':
    unittest.main()
