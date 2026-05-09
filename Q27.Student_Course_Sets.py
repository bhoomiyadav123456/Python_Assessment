"""Q27. Create tuples containing student names and courses. Convert them into sets to identify students enrolled in
multiple courses."""
course1 = ("Aman", "Riya", "Rahul")
course2 = ("Riya", "Simran", "Rahul")

set1 = set(course1)
set2 = set(course2)

print("Students in multiple courses: - Q27.Student_Course_Sets.py:9")
print(set1 & set2)

//Output:
Students in multiple courses:
{'Riya', 'Rahul'}
    