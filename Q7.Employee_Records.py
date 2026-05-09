"""Q7. Create a program that stores employee records in tuples. Each tuple should contain employee ID, name,
and salary. Display employees whose salary is above the average salary."""
employees = [
    (101, "Aman", 30000),
    (102, "Riya", 50000),
    (103, "Rahul", 40000)
]

avg_salary = sum(emp[2] for emp in employees) / len(employees)

print("Average Salary: - Q7.Employee_Records.py:11", avg_salary)

for emp in employees:
    if emp[2] > avg_salary:
        print(emp)

        //Output:
        //Average Salary: - Q7.Employee_Records.py:18 40000.0   