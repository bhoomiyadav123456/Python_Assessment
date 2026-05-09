"""Q28. Develop a menu-driven mathematical utility program using functions for factorial, prime checking, and
Armstrong number checking."""
def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    print("Factorial: - Q28.Math_Utility_Menu.py:7", fact)


def prime(n):
    flag = True

    for i in range(2, n):
        if n % i == 0:
            flag = False
            break

    if flag:
        print("Prime Number - Q28.Math_Utility_Menu.py:19")
    else:
        print("Not Prime - Q28.Math_Utility_Menu.py:21")


def armstrong(n):
    temp = n
    total = 0
    power = len(str(n))

    while temp > 0:
        digit = temp % 10
        total += digit ** power
        temp //= 10

    if total == n:
        print("Armstrong Number - Q28.Math_Utility_Menu.py:35")
    else:
        print("Not Armstrong - Q28.Math_Utility_Menu.py:37")

while True:
    print("
1.Factorial
2.Prime Check
3.Armstrong Check
4.Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        factorial(int(input("Enter number: ")))

    elif choice == 2:
        prime(int(input("Enter number: ")))

    elif choice == 3:
        armstrong(int(input("Enter number: ")))

    elif choice == 4:
        break
        
    else:
        print("Invalid Choice - Q28.Math_Utility_Menu.py:61")

//Output:
1.Factorial 
2.Prime Check
3.Armstrong Check
4.Exit
Enter choice: 1
Enter number: 5
Factorial: 120
1.Factorial
2.Prime Check
3.Armstrong Check
4.Exit
Enter choice: 2
Enter number: 7
Prime Number
1.Factorial
2.Prime Check
3.Armstrong Check
4.Exit
Enter choice: 3
Enter number: 153
Armstrong Number
1.Factorial
2.Prime Check
3.Armstrong Check
4.Exit
Enter choice: 4
Exit
    