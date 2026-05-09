"""Q17. Create a program that checks whether numbers entered by the user are Armstrong numbers using loops
and conditional statements."""
num = int(input("Enter number: "))

sum1 = 0
temp = num
power = len(str(num))

while temp > 0:
    digit = temp % 10
    sum1 += digit ** power
    temp //= 10

if sum1 == num:
    print("Armstrong Number - Q17.Armstrong_Number_Check.py:15")
else:
    print("Not Armstrong Number - Q17.Armstrong_Number_Check.py:17")

//Output:
Enter number: 153
Armstrong Number :15
