# Lab Report – Python Setup & Basics

## 1. Lab Overview

**Module:** 01 – Python Setup & Basics  
**Operating System:** Kali Linux  
**Python Version:** 3.13.14  
**Package Manager:** pip 26.1.2  
**Virtual Environment:** Python `venv`

### Objective

The objective of this practical lab was to:

- Verify Python and pip installation.
- Create and activate a Python virtual environment.
- Verify the Python interpreter path.
- Execute basic Python programs.
- Build and test simple programs using user input and output.

---

## 2. Practical Tasks Performed

### Lab 1: Verify Python Environment

**Commands executed:**

```bash
python3 --version
pip3 --version
source venv/bin/activate
which python
deactivate
```

**Observations:**

- Python version was verified as 3.13.14.
- pip version was verified as 26.1.2.
- The virtual environment was successfully activated.
- The Python interpreter path was verified as:

```text
/home/chiku/python-labs/venv/bin/python
```

- The virtual environment was successfully deactivated.

**Result:** Python installation and virtual environment verification completed.

**Evidence:** Screenshot 01

---

### Lab 2: Target Information Program

**Program:** `target_info.py`

**Execution:**

```bash
./target_info.py
```

**Input provided:**

```text
Target IP: 192.168.20.11
Service: ssh
Port: 22
```

**Observed output:**

```text
[+] Target Summary

IP Address : 192.168.20.11
Service    : ssh
Port       : 22
```

**Concepts Practiced:**

- Variables
- User input using `input()`
- String handling
- Output formatting
- Basic cybersecurity-related data collection

**Result:** The program successfully accepted target information and displayed a formatted summary.

**Evidence:** Screenshot 02

---

### Lab 3: Simple Calculator

**Program:** `calculator.py`

**Execution:**

```bash
python3 calculator.py
```

**Input provided:**

```text
First number: 50
Second number: 50
```

**Observed output:**

```text
[+] Calculator Results

Addition:       100.0
Subtraction:      0.0
Multiplication: 2500.0
Division:         1.0
```

**Concepts Practiced:**

- Numeric data types
- User input
- Type conversion
- Arithmetic operators
- Basic output formatting

**Result:** All four arithmetic operations produced the expected results.

**Evidence:** Screenshot 03

---

### Lab 4: System Information Program

**Program:** `system_info.py`

**Execution:**

```bash
./system_info.py 192.168.20.11 ssh 22
```

**Arguments provided:**

| Argument | Value |
|---|---|
| IP Address | 192.168.20.11 |
| Service | ssh |
| Port | 22 |

**Observed output:**

```text
[+] Target Summary

IP Address : 192.168.20.11
Service    : ssh
Port       : 22
```

**Concepts Practiced:**

- Command-line arguments
- `sys.argv`
- Positional argument handling
- Program execution through terminal
- Basic cybersecurity automation concepts

**Result:** The program successfully accepted command-line arguments and generated the target summary.

**Evidence:** Screenshot 04

---

## 3. Evidence Summary

| Evidence | Practical Task | Status |
|---|---|---|
| Screenshot 01 | Python and virtual environment verification | Completed |
| Screenshot 02 | Target information program | Completed |
| Screenshot 03 | Simple calculator | Completed |
| Screenshot 04 | System information program | Completed |

## 4. Skills Demonstrated

After completing these practical exercises, the following skills were demonstrated:

- Python environment verification
- Virtual environment activation and deactivation
- Executing Python scripts in Kali Linux
- Handling user input
- Working with variables and data types
- Performing arithmetic operations
- Passing command-line arguments
- Generating structured terminal output

## 5. Conclusion

The Python Setup & Basics practical exercises were successfully executed in Kali Linux.

The exercises demonstrated the ability to configure a Python development environment, work with virtual environments, execute Python scripts, process user input, perform arithmetic operations, and handle command-line arguments.

These fundamentals provide a foundation for developing more advanced Python programs and cybersecurity automation tools.

**Overall Status:** Practical exercises documented with execution evidence.
