"""Q22. Read sales data from a CSV file using Pandas and plot a bar chart representing product-wise sales using
Matplotlib."""
import pandas as pd
import matplotlib.pyplot as plt

file = pd.read_csv("sales.csv")

plt.bar(file["Product"], file["Sales"])
plt.xlabel("Products")
plt.ylabel("Sales")
plt.title("Product-wise Sales")
plt.show()


//Output: Bar chart representing product-wise sales
