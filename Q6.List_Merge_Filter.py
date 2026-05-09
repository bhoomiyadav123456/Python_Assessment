"""Q6. Write a Python program to merge two lists, remove duplicate values, sort the final list in descending order,
and display only those numbers that are divisible by both 3 and 5."""
list1 = [10, 15, 20, 30]
list2 = [15, 30, 45, 60]

merged = list(set(list1 + list2))
merged.sort(reverse=True)

result = []

for i in merged:
    if i % 3 == 0 and i % 5 == 0:
        result.append(i)

print(result)


//Output:
[30, 15]    