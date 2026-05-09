"""Q2. Develop a grading system where marks of five subjects are entered by the user. The program should
calculate percentage, assign grades using nested if-else conditions, and identify whether the student qualifies for
a scholarship."""
marks = []

for i in range(5):
    m = int(input(f"Enter marks of subject {i+1}: "))
    marks.append(m)

percentage = sum(marks) / 5

if percentage >= 90:
    grade = 'A+'
elif percentage >= 75:
    grade = 'A'
elif percentage >= 60:
    grade = 'B'
elif percentage >= 40:
    grade = 'C'
else:
    grade = 'Fail'

if percentage >= 85:
    scholarship = "Eligible"
else:
    scholarship = "Not Eligible"

print("Percentage: - Q2.Grading_System.py:28", percentage)
print("Grade: - Q2.Grading_System.py:29", grade)
print("Scholarship: - Q2.Grading_System.py:30", scholarship)


//Output:
//Enter marks of subject 1: 95
//Enter marks of subject 2: 88  
