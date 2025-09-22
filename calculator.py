#!/usr/bin/env python3
"""
calculator.py
Simple CLI calculator with functions for each operation, input validation,
a menu loop, and ability to reuse the last result by typing 'ans'.
"""

import sys
from typing import Callable, Optional, Dict, Any

def add(a: float, b: float) -> float:
    return a + b

def subtract(a: float, b: float) -> float:
    return a - b

def multiply(a: float, b: float) -> float:
    return a * b

def divide(a: float, b: float) -> float:
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b

def power(a: float, b: float) -> float:
    return a ** b

def modulo(a: float, b: float) -> float:
    if b == 0:
        raise ZeroDivisionError("Cannot modulo by zero.")
    return a % b

# Operation mapping: key -> metadata
OPERATIONS: Dict[str, Dict[str, Any]] = {
    "1": {"name": "Add",      "func": add,      "symbol": "+"},
    "2": {"name": "Subtract", "func": subtract, "symbol": "-"},
    "3": {"name": "Multiply", "func": multiply, "symbol": "*"},
    "4": {"name": "Divide",   "func": divide,   "symbol": "/"},
    "5": {"name": "Power",    "func": power,    "symbol": "**"},
    "6": {"name": "Modulo",   "func": modulo,   "symbol": "%"},
    "7": {"name": "Exit",     "func": None,      "symbol": ""},
}

def parse_number(s: str, last_result: Optional[float]) -> float:
    s_clean = s.strip()
    if s_clean.lower() == "ans":
        if last_result is None:
            raise ValueError("'ans' is not available yet.")
        return last_result
    # Allow underscores and scientific notation
    s_clean = s_clean.replace("_", "")
    try:
        return float(s_clean)
    except ValueError:
        raise ValueError(f"Invalid number: {s}")

def format_num(n: float) -> str:
    # present integers without .0
    if isinstance(n, float) and n.is_integer():
        return str(int(n))
    return str(n)

def show_menu() -> None:
    print("\n===== CLI Calculator =====")
    for key in sorted(OPERATIONS.keys(), key=int):
        print(f"{key}. {OPERATIONS[key]['name']}")
    print("==========================")

def get_operand(prompt: str, last_result: Optional[float]) -> float:
    while True:
        s = input(prompt).strip()
        try:
            return parse_number(s, last_result)
        except ValueError as e:
            print("Error:", e)

def main() -> None:
    last_result: Optional[float] = None
    try:
        while True:
            show_menu()
            choice = input("Choose an option (1-7): ").strip()
            if choice not in OPERATIONS:
                print("Please enter a number from 1 to 7.")
                continue

            if choice == "7":
                print("Goodbye! 👋")
                break

            op = OPERATIONS[choice]
            name: str = op["name"]
            func: Callable[[float, float], float] = op["func"]  # type: ignore
            symbol: str = op["symbol"]

            a = get_operand("Enter first number (or 'ans'): ", last_result)
            b = get_operand("Enter second number (or 'ans'): ", last_result)

            try:
                result = func(a, b)
            except ZeroDivisionError as zde:
                print("Math error:", zde)
                continue
            except Exception as e:
                print("Unexpected error:", e)
                continue

            print(f"\n{name}: {format_num(a)} {symbol} {format_num(b)} = {format_num(result)}")
            last_result = result

    except KeyboardInterrupt:
        print("\nInterrupted. Exiting...")
        sys.exit(0)

if __name__ == "__main__":
    main()
