"""Q12. Develop a calculator program that handles division by zero, invalid inputs, and incorrect operations using
multiple exception blocks."""
try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    op = input("Enter operator (+,-,*,/): ")

    if op == '+':
        print(a + b)
    elif op == '-':
        print(a - b)
    elif op == '*':
        print(a * b)
    elif op == '/':
        print(a / b)
    else:
        print("Invalid Operator - Q12.Exception_Calculator.py:17")

except ZeroDivisionError:
    print("Cannot divide by zero - Q12.Exception_Calculator.py:20")

except ValueError:
    print("Invalid Input - Q12.Exception_Calculator.py:23")

//Output:
//Enter first number: 10        
//Enter second number: 5
//Enter operator (+,-,*,/): +
//15 - Q12.Exception_Calculator.py:29       