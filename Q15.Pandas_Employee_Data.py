"""Q15. Write a Pandas program to read employee data from a CSV file and display department-wise average
salary and highest salary employee."""

import pandas as pd
file = pd.read_csv("employee.csv")

print(file.groupby("Department - Q15.Pandas_Employee_Data.py:7")["Salary"].mean())

highest = file.loc[file["Salary"].idxmax()]
print(highest )

    //Output:
    //Department - Q15.Pandas_Employee_Data.py:13               
    //HR          35000.0
    //IT          45000.0   
    //Name        Riya
    //Department IT
    //Salary      50000 