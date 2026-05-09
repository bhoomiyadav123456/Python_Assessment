"""Q5. Design a Python function that accepts a list of integers and returns the second largest and second smallest
element without using built-in sorting functions."""
def find_values(lst):
    unique = []

    for i in lst:
        if i not in unique:
            unique.append(i)

    largest = second_largest = float('-inf')
    smallest = second_smallest = float('inf')

    for num in unique:
        if num > largest:
            second_largest = largest
            largest = num
        elif num > second_largest:
            second_largest = num

        if num < smallest:
            second_smallest = smallest
            smallest = num
        elif num < second_smallest:
            second_smallest = num

    return second_largest, second_smallest

numbers = [10, 20, 5, 8, 30]
print(find_values(numbers))

//Output:
(20, 8)
