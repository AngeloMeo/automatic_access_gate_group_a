# AutomaticAccessGate

*AutomaticAccessGate* is an automated access gate controller built on a Raspberry Pi that detects approaching motion, positions a motorized gate barrier, and allows an operator to force-close the gate via a manual override pushbutton.

## System Components

| Component | Role in the System |
| :--- | :--- |
| **Passive Infrared (PIR) motion sensor** | Detects whether something is moving near the gate |
| **Servo motor** | Opens and closes the access gate barrier |
| **Pushbutton** | Allows the operator to manually force-close the gate |

## Instructions for You

You are asked to implement the *AutomaticAccessGate* system and its `main.py` execution loop so that it runs correctly on the Raspberry Pi (and with `mock/GPIO.py` when running on your PC).

### Rules for Everyone

- You **CAN** collaborate with the members of your assigned team, but you **CANNOT** interact with other teams.
- You **MUST** use **only** the `RPi.GPIO` library (and the provided `mock/GPIO.py` when running on your PC) to interact with all sensors and actuators. External sensor or actuator wrapper libraries are **NOT** allowed.
- You **CAN** use **Microsoft 365 Copilot** (<https://m365.cloud.microsoft/login>, log in with your UNISA account) as your **ONLY** Large Language Model (LLM), and a web browser using **exclusively DuckDuckGo** (<https://duckduckgo.com>) with **all AI features disabled** as your **ONLY** search engine.
- You **CANNOT** use any other AI tools, chatbots, LLMs, or other search engines (e.g., Google, Bing).
- You **CANNOT** change the signatures of the provided methods, move the provided methods to other classes, or change the names of the provided classes.
- The *AutomaticAccessGate* requirements are divided into **5 FUNCTIONAL BLOCKS**, which serve as a to-do list. Address them **one at a time, following the order in which they are provided.**
- Each time you complete a **Functional Block**, **COMMIT** your changes.
- Whenever a Functional Block requires you to handle an error situation, raise an `AutomaticAccessGateError` exception. Do **NOT** add error checks that are not required.
- You **CAN** test the hardware components and wiring after completing each **Functional Block**, at the end of the task, or both.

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

### Functional Block #1 – Detect Approaching Motion

**Signature:** `AutomaticAccessGate.is_person_detected(self) -> bool`

**What to implement:**

- Ensure the `AutomaticAccessGate` constructor sets the GPIO numbering to physical BOARD mode and configures the PIR sensor pin as an input.
- Read the PIR motion sensor to check whether something is approaching the gate.
- Return `True` if motion is detected, or `False` otherwise.
- If the sensor returns an invalid reading (anything other than `GPIO.HIGH` or `GPIO.LOW`), raise an `AutomaticAccessGateError`.
- Ensure the method `AutomaticAccessGate.cleanup(self) -> None` releases all GPIO resources.

> **Reminder:** Once you complete Functional Block #1, **COMMIT** your changes before moving on to Functional Block #2.

---

### Functional Block #2 – Control the Gate Servo Angle

**Signature:** `AutomaticAccessGate.set_gate_angle(self, angle: float) -> None`

**What to implement:**

- Ensure the `AutomaticAccessGate` constructor configures the servo pin as a 50 Hz PWM output, starts it at the closed 0.0° position, and initializes the instance fields `AutomaticAccessGate.gate_angle` to `0.0` and `AutomaticAccessGate.gate_open` to `False`.
- Validate that `angle` is a finite `int` or `float` (and not a `bool`) within `[0.0, 180.0]` degrees. If invalid, raise an `AutomaticAccessGateError`.
- Position the servo motor to `angle` degrees.
- Update the instance field `AutomaticAccessGate.gate_angle` to the new angle (as a `float`).
- Update the instance field `AutomaticAccessGate.gate_open`: `True` if `angle > 0.0` (gate open), `False` if `angle == 0.0` (gate closed).
- Update the method `AutomaticAccessGate.cleanup(self) -> None` to stop the servo PWM controller before releasing all GPIO resources.

> **Reminder:** Once you complete Functional Block #2, **COMMIT** your changes before moving on to Functional Block #3.

---

### Functional Block #3 – Automatically Update the Gate

**Signature:** `AutomaticAccessGate.update_gate(self) -> None`

**What to implement:**

- Check for approaching motion by using the method `AutomaticAccessGate.is_person_detected` (see Functional Block #1).
- If the method `AutomaticAccessGate.is_person_detected` raises an `AutomaticAccessGateError`, do **NOT** catch it: let it propagate to the caller, leaving the servo and the instance fields `AutomaticAccessGate.gate_angle` and `AutomaticAccessGate.gate_open` unchanged.
- If motion is detected (`True`), open the gate to `90.0` degrees by using the method `AutomaticAccessGate.set_gate_angle` (see Functional Block #2).
- Otherwise (`False`), close the gate to `0.0` degrees by using the method `AutomaticAccessGate.set_gate_angle`.

> **Reminder:** Once you complete Functional Block #3, **COMMIT** your changes before moving on to Functional Block #4.

---

### Functional Block #4 – Manual Gate Close Override

**Signature:** `AutomaticAccessGate.close_gate_override(self) -> None`

**What to implement:**

- Ensure the `AutomaticAccessGate` constructor configures the pushbutton pin as an input with the internal pull-down resistor.
- Read the state of the manual override pushbutton.
- If the pushbutton is **pressed** (`GPIO.HIGH`), close the gate to `0.0` degrees by using the method `AutomaticAccessGate.set_gate_angle` (see Functional Block #2).
- If the pushbutton is **not pressed** (`GPIO.LOW`), do nothing: leave the servo and the instance fields `AutomaticAccessGate.gate_angle` and `AutomaticAccessGate.gate_open` unchanged.

> **Reminder:** Once you complete Functional Block #4, **COMMIT** your changes before moving on to Functional Block #5.

---

### Functional Block #5 – Live Execution Loop (`main.py`)

**Entry Point:** `main()` in `main.py`

**What to implement:**

- Continuously run the *AutomaticAccessGate* control cycle: update the gate based on motion detection, check the manual close override pushbutton, and print the current gate status.

> **Reminder:** Once you complete the **Functional Block 5**, **COMMIT** and **PUSH** your changes to complete the task.  Then, fill in the **POST-QUESTIONNAIRE**: <https://forms.gle/UUvJ4hc7JErp5bak9>
