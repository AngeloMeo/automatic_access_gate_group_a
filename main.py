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
                #########################################
                ####### IMPLEMENT YOUR CODE HERE ########

                gate.update_gate()
                gate.close_gate_override()

                if gate.gate_open:
                    print("Gate open at", gate.gate_angle, "degrees")
                else:
                    print("Gate closed at", gate.gate_angle, "degrees")


                #########################################
            except AutomaticAccessGateError as e:
                print(f"[FAULT] {e}")
            time.sleep(0.3)
    except KeyboardInterrupt:
        print("\nShutting down AutomaticAccessGate...")
    finally:
        gate.cleanup()


if __name__ == "__main__":
    main()
