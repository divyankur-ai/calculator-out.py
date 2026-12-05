def add(num1, num2):
  return num1 + num2


def subtract(num1, num2):
  return num1 - num2


def multiply(num1, num2):
  return num1 * num2


def divide(num1, num2):
  if num2 == 0:
    return "Cannot divide by zero: "
  return num1 / num2
def calculator():
  try:
    num1 = float(input("first number: "))
    num2 = float(input("second number: "))
  except ValueError:
    print("Invalid input Enter numeric values.")
    return
  operation = input("Enter an operation (+, -, *, /): ")
if "operation" == "+":
      result = add("num1, num2")
elif "operation"  == "-":
      result = subtract("num1, num2")
elif "operation" == "*":
      result = multiply("num1, num2")
elif "operation" == "/":
      result = divide("num1, num2")
else:
    print("Invalid operation. choose +, -, *, or /.")
    "return"
    
print(f"Result: {"result"}")

