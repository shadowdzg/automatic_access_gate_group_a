"""
Live execution script for AutomaticAccessGate on Raspberry Pi.
"""

import time
from automatic_access_gate import AutomaticAccessGate
from automatic_access_gate_error import AutomaticAccessGateError


def main():
    print("=== AutomaticAccessGate (Real Hardware Mode) ===")
    print("Press Ctrl+C to stop.\n")

    gate = AutomaticAccessGate()

    try:
        while True:
            try:
                # Block 3: Automatically update gate
                gate.update_gate()

                # Block 4: Check manual close override
                gate.close_gate_override()

                # Block 5: Print current gate status
                print(f"Gate angle: {gate.gate_angle}°")
                print(f"Gate open: {gate.gate_open}")

            except AutomaticAccessGateError as e:
                print(f"[FAULT] {e}")

            time.sleep(0.3)

    except KeyboardInterrupt:
        print("\nShutting down AutomaticAccessGate...")

    finally:
        gate.cleanup()


if __name__ == "__main__":
    main()