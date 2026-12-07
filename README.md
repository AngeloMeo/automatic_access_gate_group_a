# AutomaticAccessGate

*AutomaticAccessGate* is an automated access gate controller built on a Raspberry Pi that detects approaching something, positions a motorized gate barrier, and allows an operator to force-close the gate via a manual override pushbutton.

## System Components

| Component | Model | Role in the System |
| :--- | :--- | :--- |
| **Passive Infrared (PIR) motion sensor** | HC-SR501 | Detects whether something is moving near the gate |
| **Servo motor** | SG90 | Opens and closes the access gate barrier |
| **Pushbutton** | B3F-1020 | Allows the operator to manually force-close the gate |

## Instructions for You

You are asked to implement the *AutomaticAccessGate* system and its `main.py` execution loop so that it runs correctly on the Raspberry Pi (and with `mock/GPIO.py` when running on your PC).

### Rules for Everyone

- You **CAN** collaborate with the members of your assigned team, but you **CANNOT** interact with other teams.
- You **CAN** use Large Language Models (LLMs) and online documentation/resources to support your design, wiring, and implementation.
- You **CANNOT** change the signatures of the provided methods, move the provided methods to other classes, or change the names of the provided classes.
- The *AutomaticAccessGate* requirements are divided into **5 FUNCTIONAL BLOCKS**, which serve as a to-do list. Address them **one at a time, following the order in which they are provided.**
- Each time you complete a **Functional Block**, **COMMIT** your changes.
- Whenever a Functional Block requires you to handle an error situation, raise an `AutomaticAccessGateError` exception. Do **NOT** add error checks that are not required.

## Project Structure

```
automatic_access_gate/
├── mock/
│   ├── __init__.py                   # Marks mock as a Python package
│   └── GPIO.py                       # Mock of the RPi.GPIO library (for PC development)
├── automatic_access_gate_error.py    # AutomaticAccessGateError exception
├── automatic_access_gate.py          # AutomaticAccessGate class (to be implemented)
├── main.py                           # Live execution loop on Raspberry Pi (to be implemented)
└── README.md
```

## Functional Blocks

### Functional Block #1 – Detect Approaching Person

**Signature:** `AutomaticAccessGate.is_person_detected(self) -> bool`

**What to implement:**

- Read the PIR motion sensor to check whether something is approaching the gate.
- Return `True` if motion is detected, or `False` otherwise.
- If the sensor returns an invalid reading (not a valid digital low/high signal), raise an `AutomaticAccessGateError`.

> **Reminder:** Once you complete Functional Block #1, **COMMIT** your changes before moving on to Functional Block #2.

---

### Functional Block #2 – Control the Gate Servo Angle

**Signature:** `AutomaticAccessGate.set_gate_angle(self, angle: float) -> None`

**Parameters:**

- `angle (float)`: target gate barrier angle in degrees, valid within `[0.0, 180.0]` inclusive (`0.0` = closed, `90.0` = open).

**What to implement:**

- Validate that `angle` is a finite `int` or `float` (and not a `bool`) within `[0.0, 180.0]` degrees. If invalid or out of range, raise an `AutomaticAccessGateError`.
- Position the SG90 servo motor to `angle` degrees.
- Update `self.gate_angle = float(angle)` and set `self.gate_open = (float(angle) > 0.0)`.

> **Reminder:** Once you complete Functional Block #2, **COMMIT** your changes before moving on to Functional Block #3.

---

### Functional Block #3 – Automatically Update the Gate

**Signature:** `AutomaticAccessGate.update_gate(self) -> None`

**What to implement:**

- Check for an approaching person by calling `self.is_person_detected()`.
- If `self.is_person_detected()` raises an `AutomaticAccessGateError`, do **NOT** catch it: let it propagate to the caller, leaving the gate, `self.gate_angle`, and `self.gate_open` unchanged.
- If a person is detected (`True`), open the gate to `90.0` degrees by calling `self.set_gate_angle(90.0)`.
- Otherwise (`False`), close the gate to `0.0` degrees by calling `self.set_gate_angle(0.0)`.

> **Reminder:** Once you complete Functional Block #3, **COMMIT** your changes before moving on to Functional Block #4.

---

### Functional Block #4 – Manual Gate Close Override

**Signature:** `AutomaticAccessGate.close_gate_override(self) -> None`

**What to implement:**

- Read the state of the manual override pushbutton.
- If the pushbutton is **pressed**, close the gate to `0.0` degrees by calling `self.set_gate_angle(0.0)`.
- If the pushbutton is **not pressed**, do nothing and leave the gate, `self.gate_angle`, and `self.gate_open` unchanged.
- Ensure `cleanup(self) -> None` stops the servo and releases all GPIO resources.

> **Reminder:** Once you complete Functional Block #4, **COMMIT** your changes before moving on to Functional Block #5.

---

### Functional Block #5 – Live Execution Loop (`main.py`)

**Entry Point:** `main()` in `main.py`

**What to implement:**

- Continuously run the *AutomaticAccessGate* control cycle: update the gate based on motion detection, check the manual close override pushbutton, and print the current gate status.

> **Reminder:** Once you complete Functional Block #5, **COMMIT** and **PUSH** your changes to complete the task.
