# Name: Shejal Das | Roll No: RU-25-11349 | Unit: 2 | Question: 2.3
# Fault-tolerant scientific calculator and logger
import math

class NegativeSqrtError(Exception):
    pass

history = []

def calculate(op, x, y=None):
    if op == "add": return x + y
    if op == "subtract": return x - y
    if op == "multiply": return x * y
    if op == "divide": return x / y
    if op == "power": return x ** y
    if op == "sqrt":
        if x < 0: raise NegativeSqrtError("Square root of negative number is not allowed.")
        return math.sqrt(x)
    if op == "log": return math.log(x)
    if op == "sin": return math.sin(math.radians(x))
    if op == "cos": return math.cos(math.radians(x))
    raise ValueError("Unknown operation")

while True:
    op = input("\nOperation (add/subtract/multiply/divide/power/sqrt/log/sin/cos/exit): ").lower()
    if op == "exit": break
    try:
        x = float(input("Enter first number: "))
        y = None
        if op in ("add", "subtract", "multiply", "divide", "power"):
            y = float(input("Enter second number: "))
        result = calculate(op, x, y)
    except (ValueError, ZeroDivisionError, OverflowError, NegativeSqrtError) as error:
        print("Error:", error)
    else:
        print("Result:", result)
        history.append((op, x, y, result))
    finally:
        print("Audit status: calculation attempt completed.")

print("\nValid calculation history:")
for item in history:
    print(item)
