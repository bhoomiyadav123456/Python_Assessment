"""Q29. Create a DataFrame containing student marks in multiple subjects. Calculate total marks, percentage, and
assign grades using apply() function."""
import pandas as pd

students = {
    "Math": [80, 70, 90],
    "Science": [85, 75, 95],
    "English": [78, 88, 92]
}

df = pd.DataFrame(students)

df["Total"] = df.sum(axis=1)
df["Percentage"] = df["Total"] / 3


def grade(p):
    if p >= 90:
        return 'A'
    elif p >= 75:
        return 'B'
    else:
        return 'C'


df["Grade"] = df["Percentage"].apply(grade)

print(df)


//Output:
   Math  Science  English  Total  Percentage Grade
0   80       85       78    243       81.0     B
1   70       75       88    233       77.67     B
2   90       95       92    277       92.33     A   