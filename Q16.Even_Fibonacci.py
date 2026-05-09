"""Q16. Write a Python program using functions and loops to generate Fibonacci numbers up to N and store only
even Fibonacci numbers in a list."""
n = int(input("Enter limit: "))

a, b = 0, 1

even_fibo = []

while a <= n:
    if a % 2 == 0:
        even_fibo.append(a)

    a, b = b, a + b

print("Even Fibonacci Numbers: - Q16.Even_Fibonacci.py:15", even_fibo)

//Output:
Enter limit: 100
Even Fibonacci Numbers: [0, 2, 8, 34]
