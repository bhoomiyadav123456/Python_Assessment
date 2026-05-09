"""Q19. Write a function that accepts a list of integers and returns a new list containing factorial of only even
numbers."""
import math

def even_factorial(lst):
    result = []

    for i in lst:
        if i % 2 == 0:
            result.append(math.factorial(i))

    return result

numbers = [1, 2, 3, 4, 5, 6]
print(even_factorial(numbers))


//Output:
[2, 24, 720]