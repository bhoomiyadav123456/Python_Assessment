"""Q21. Generate a NumPy array of student marks and convert it into a Pandas DataFrame. Display highest marks,
average marks, and subject-wise statistics."""
import numpy as np
import pandas as pd

marks = np.array([[80, 90, 85], [70, 75, 80], [88, 92, 95]])

df = pd.DataFrame(marks, columns=["Math", "Science", "English"])

print(df)
print("Highest Marks:
", df.max())
print("Average Marks:
", df.mean())
print("Statistics:
", df.describe())

//Output:
   Math  Science  English   
0    80       90       85
1    70       75       80   
2    88       92       95
Highest Marks:
 Math        88 
Science     92 
English     95    
dtype: int64
Average Marks:      
    Math        79.333333
Science     85.666667
English     86.666667
Statistics:
             Math    Science     English
count   3.000000   3.000000   3.000000
mean   79.333333  85.666667  86.666667
std     9.290000   8.021667   7.637626
min    70.000000  75.000000  80.000000
25%    75.000000  82.500000  82.500000
50%    80.000000  90.000000  85.000
75%    84.000000  91.000000  90.000000
max    88.000000  92.000000  95.000000