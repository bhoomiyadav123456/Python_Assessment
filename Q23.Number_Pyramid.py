"""Q23. Write a program to print a pyramid pattern of numbers and calculate the sum of all numbers printed in the
pattern."""
rows = int(input("Enter rows: "))

sum1 = 0

for i in range(1, rows + 1):
    for j in range(1, i + 1):
        print(j, end=" ")
        sum1 += j
    print()

print("Sum: - Q23.Number_Pyramid.py:13", sum1)


//Output:
Enter rows: 5
1 2
1 2 3
1 2 3 4
1 2 3 4 5
Sum: 35 
