# Name: Dikesh Kumar | Roll No: RU-25-10465 | Unit: 2 | Question: 2.3
# Fault-Tolerant Scientific Calculator & Logger

import math

class NegativeSqrtError(Exception):
    pass

history = []

def calculate(operation, a, b=None):
    if operation == "add": return a + b
    if operation == "subtract": return a - b
    if operation == "multiply": return a * b
    if operation == "divide":
        if b == 0: raise ZeroDivisionError("Cannot divide by zero")
        return a / b
    if operation == "power": return a ** b
    if operation == "sqrt":
        if a < 0: raise NegativeSqrtError("Square root of a negative number is not real")
        return math.sqrt(a)
    if operation == "log":
        if a <= 0: raise ValueError("Logarithm input must be positive")
        return math.log(a)
    if operation == "sin": return math.sin(math.radians(a))
    if operation == "cos": return math.cos(math.radians(a))
    if operation == "tan": return math.tan(math.radians(a))
    raise ValueError("Unknown operation")

while True:
    print("\\nOperations: add, subtract, multiply, divide, power, sqrt, log, sin, cos, tan, exit")
    op = input("Operation: ").strip().lower()
    if op == "exit": break
    try:
        a = float(input("First number (or angle): "))
        b = None
        if op in {"add", "subtract", "multiply", "divide", "power"}:
            b = float(input("Second number: "))
        result = calculate(op, a, b)
    except (ValueError, ZeroDivisionError, OverflowError, NegativeSqrtError) as error:
        print("Calculation error:", error)
    else:
        print("Result:", result)
        history.append({"operation": op, "a": a, "b": b, "result": result})
    finally:
        print("Audit: calculation attempt completed.")

print("\\nValid calculation history:")
for entry in history:
    print(entry)
