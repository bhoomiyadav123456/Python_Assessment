"""Q8. Write a Python program to perform union, intersection, symmetric difference, and subset operations on two
sets entered by the user.""""
set1 = set(map(int, input("Enter first set: ").split()))
set2 = set(map(int, input("Enter second set: ").split()))

print("Union: - Q8.Set_Operations.py:6", set1 | set2)
print("Intersection: - Q8.Set_Operations.py:7", set1 & set2)
print("Symmetric Difference: - Q8.Set_Operations.py:8", set1 ^ set2)
print("Subset: - Q8.Set_Operations.py:9", set1.issubset(set2))


//Output:
//Enter first set: 1 2 3 4  
//Enter second set: 3 4 5 6 
//Union: - Q8.Set_Operations.py:15 {1, 2, 3, 4, 5, 6}
//Intersection: - Q8.Set_Operations.py:16 {3, 4}        
//Symmetric Difference: - Q8.Set_Operations.py:17 {1, 2, 5, 6}
//Subset: - Q8.Set_Operations.py:18 False
