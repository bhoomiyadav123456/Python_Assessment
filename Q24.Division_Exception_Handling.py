"""Q24. Create a function for division of two numbers and use exception handling to validate inputs and avoid
runtime errors."""
def divide(a, b):
    try:
        result = a / b
        print("Result: - Q24.Division_Exception_Handling.py:6", result)

    except ZeroDivisionError:
        print("Cannot divide by zero - Q24.Division_Exception_Handling.py:9")

    except ValueError:
        print("Invalid Input - Q24.Division_Exception_Handling.py:12")

x = int(input("Enter first number: "))
y = int(input("Enter second number: "))

divide(x, y)

//Output:
Enter first number: 10
Enter second number: 0
Cannot divide by zero                                                            