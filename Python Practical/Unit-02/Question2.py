# Q2:Fault-Tolerant Scientific Calculator & Logge

import math

history = []


class NegativeSqrtError(Exception):
    pass



def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b

def power(a, b):
    return a ** b

def square_root(a):
    if a < 0:
        raise NegativeSqrtError("Negative number not allowed")
    return math.sqrt(a)

def logarithm(a):
    return math.log(a)

def sine(a):
    return math.sin(math.radians(a))

def cosine(a):
    return math.cos(math.radians(a))

def tangent(a):
    return math.tan(math.radians(a))



while True:

    print("\n--- SCIENTIFIC CALCULATOR ---")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Square Root")
    print("7. Logarithm")
    print("8. Sine")
    print("9. Cosine")
    print("10. Tangent")
    print("11. Show History")
    print("12. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 12:
            print("Calculator Closed")
            break

        elif choice == 11:
            print("Calculation History:")
            for item in history:
                print(item)
            continue

        elif choice >= 1 and choice <= 5:

            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            if choice == 1:
                result = add(a, b)

            elif choice == 2:
                result = subtract(a, b)

            elif choice == 3:
                result = multiply(a, b)

            elif choice == 4:
                result = divide(a, b)

            elif choice == 5:
                result = power(a, b)

        elif choice == 6:
            a = float(input("Enter number: "))
            result = square_root(a)

        elif choice == 7:
            a = float(input("Enter number: "))
            result = logarithm(a)

        elif choice == 8:
            a = float(input("Enter angle: "))
            result = sine(a)

        elif choice == 9:
            a = float(input("Enter angle: "))
            result = cosine(a)

        elif choice == 10:
            a = float(input("Enter angle: "))
            result = tangent(a)

        else:
            print("Invalid Choice")
            continue

    except ValueError:
        print("Error: Enter a valid number")

    except ZeroDivisionError:
        print("Error: Cannot divide by zero")

    except OverflowError:
        print("Error: Number is too large")

    except NegativeSqrtError as e:
        print("Error:", e)

    except Exception as e:
        print("Error:", e)

    else:
        print("Result:", result)
        history.append(result)

    finally:
        print("Audit Status: Operation Checked")