"""Q3. Create a program that generates the first N prime numbers using a for loop and also calculates the sum and
average of those prime numbers."""
n = int(input("Enter number of primes: "))
count = 0
num = 2
prime_list = []

while count < n:
    prime = True

    for i in range(2, num):
        if num % i == 0:
            prime = False
            break

    if prime:
        prime_list.append(num)
        count += 1

    num += 1

print("Prime Numbers: - Q3.Prime_Numbers.py:22", prime_list)
print("Sum: - Q3.Prime_Numbers.py:23", sum(prime_list))
print("Average: - Q3.Prime_Numbers.py:24", sum(prime_list)/len(prime_list))


//Output:
//Enter number of primes: 5
//Prime Numbers: - Q3.Prime_Numbers.py:29 [2, 3, 5, 7, 11]
//Sum: - Q3.Prime_Numbers.py:30 28     
//Average: - Q3.Prime_Numbers.py:31 5.6