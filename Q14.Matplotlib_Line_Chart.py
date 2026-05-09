"""Q14. Create a line chart using Matplotlib to display monthly sales data of a company. Add title, labels, legend,
and grid for better visualization."""
import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr", "May"]
sales = [100, 150, 200, 250, 300]

plt.plot(months, sales, label="Sales")
plt.title("Monthly Sales")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.legend()
plt.grid(True)
plt.show()


