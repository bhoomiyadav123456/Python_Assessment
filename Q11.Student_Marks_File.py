"""Q11. Create a text file containing student marks. Read the file and display the topper, average marks, and
students scoring below average."""
file = open("marks.txt", "r")
lines = file.readlines()

marks = {}

for line in lines:
    name, score = line.strip().split()
    marks[name] = int(score)

avg = sum(marks.values()) / len(marks)

topper = max(marks, key=marks.get)

print("Topper: - Q11.Student_Marks_File.py:16", topper)
print("Average: - Q11.Student_Marks_File.py:17", avg)

print("Below Average: - Q11.Student_Marks_File.py:19")
for k, v in marks.items():
    if v < avg:
        print(k)

file.close()

//Output:
//Topper: - Q11.Student_Marks_File.py:27 Riya
//Average: - Q11.Student_Marks_File.py:28 85.0
//Below Average: - Q11.Student_Marks_File.py:29
//Alice
//Bob