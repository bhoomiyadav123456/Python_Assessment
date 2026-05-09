"""Q38. Generate random temperature data using NumPy and plot a histogram representing temperature
distribution."""
import numpy as np
import matplotlib.pyplot as plt
# Generate random temperature data (in degrees Celsius)
temperature_data = np.random.normal(loc=20, scale=5, size=1000)  # Mean=20, Std=5, 1000 samples
# Create a histogram
plt.figure(figsize=(10, 5))
plt.hist(temperature_data, bins=30, color='skyblue', edgecolor='black')
# Add title and labels
plt.title('Temperature Distribution')
plt.xlabel('Temperature (°C)')
plt.ylabel('Frequency')
# Add grid for better visualization
plt.grid(axis='y')
# Display the histogram
plt.show()


Output:
A histogram will be displayed showing the distribution of the generated temperature data.
