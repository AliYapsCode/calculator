# Calculator

A minimal command-line calculator written in Python. It asks for an operator and two whole numbers, then prints the result.

## Requirements

- Python 3

## Run

```bash
python calculator.py
```

## Usage

Enter one of the supported operators when prompted, followed by the two numbers:

```text
Enter an operator: +
Enter a number1: 12
Enter a number2: 8
20
```

Supported operators are `+` (addition), `-` (subtraction), `*` (multiplication), and `/` (division). Anything else prints "Wrong input or operator".

## Notes

Inputs are read as integers, so decimal numbers are not supported. This is a single-run script with no loop or persistent state.
